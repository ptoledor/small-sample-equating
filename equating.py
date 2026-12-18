"""Item-difficulty estimators and score correction for exams built from a question bank,
where each student answers only a subset of the questions (incomplete assignment).

Conventions
-----------
X : boolean matrix (students x items). X[i, j] is True if item j was assigned to student i.
E : score matrix of the same shape. Only cells with X[i, j] True are read.
d : item effects. d[j] > 0 means item j is EASIER than average (same sign as the original thesis).

The corrected score of student i is the mean over their assigned items of (E[i, j] - d[j]).
The target is the mean score the student would have obtained answering ALL items.
"""
from __future__ import annotations

import numpy as np

__all__ = [
    "correct_scores",
    "no_correction",
    "pairwise_thesis",
    "pairwise_thesis_app",
    "item_mean",
    "additive_ls",
    "additive_shrunk",
    "ESTIMATORS",
    "random_assignment",
    "balanced_assignment",
    "redundancy_score",
    "redundancy_lower_bound",
]


def _check(X, E):
    X = np.asarray(X, dtype=bool)
    E = np.asarray(E, dtype=float)
    if X.ndim != 2 or X.shape != E.shape:
        raise ValueError("X and E must be 2-D arrays with the same shape")
    if (X.sum(axis=1) == 0).any():
        raise ValueError("some students have no assigned items")
    if np.isnan(E[X]).any():
        raise ValueError("missing scores in assigned cells")
    return X, E


def correct_scores(X, E, d, bonus_only: bool = False, clip=None):
    """Corrected mean score per student.

    bonus_only : never lower a student's observed mean (the thesis' 'Method 2').
    clip       : optional (low, high) bounds for the corrected mean.
    """
    X, E = _check(X, E)
    d = np.asarray(d, dtype=float)
    if d.shape != (X.shape[1],):
        raise ValueError("d must have one value per item")
    n_i = X.sum(axis=1)
    observed = np.where(X, E, 0.0).sum(axis=1) / n_i
    corrected = np.where(X, E - d[None, :], 0.0).sum(axis=1) / n_i
    if bonus_only:
        corrected = np.maximum(corrected, observed)
    if clip is not None:
        corrected = np.clip(corrected, clip[0], clip[1])
    return corrected


# --------------------------------------------------------------------------- estimators

def no_correction(X, E):
    """Identity: report the observed mean."""
    X, _ = _check(X, E)
    return np.zeros(X.shape[1])


def pairwise_thesis(X, E):
    """Algorithm 1 of the thesis, exactly as written.

    D(j) = mean over students i who got j, and over every item k assigned to i (k == j included),
    of E[i, j] - E[i, k]. Because every student contributes the same number of comparisons,
    this equals the mean over those students of (E[i, j] - observed mean of student i):
    it is one alternating-least-squares step of the additive model, started at d = 0.
    Not centred, as in the thesis.
    """
    X, E = _check(X, E)
    d = np.zeros(X.shape[1])
    for j in range(X.shape[1]):
        rows = X[:, j]
        if rows.any():
            Xi, Ei = X[rows], E[rows]
            d[j] = (Ei[:, [j]] - Ei)[Xi].mean()
    return d


def pairwise_thesis_app(X, E):
    """Variant shipped in the 2022 Streamlit app: sum of differences / (number of comparisons - 1).
    The '- 1' has no justification and slightly inflates the estimates. Kept only for comparison."""
    X, E = _check(X, E)
    d = np.zeros(X.shape[1])
    for j in range(X.shape[1]):
        rows = X[:, j]
        diffs = (E[rows][:, [j]] - E[rows])[X[rows]]
        if diffs.size > 1:
            d[j] = diffs.sum() / (diffs.size - 1)
    return d


def item_mean(X, E):
    """Naive baseline: item mean (among students who answered it) minus the overall mean.
    Ignores who answered each item, i.e. assumes randomly equivalent groups per item."""
    X, E = _check(X, E)
    overall = E[X].mean()
    cnt = X.sum(axis=0)
    m = np.where(cnt > 0, np.where(X, E, 0.0).sum(axis=0) / np.maximum(cnt, 1), overall)
    d = m - overall
    return d - d.mean()


def additive_ls(X, E, lam: float = 0.0, max_iter: int = 1000, tol: float = 1e-10):
    """Additive model E[i, j] = a[i] + d[j] + error, fitted by (ridge-penalised) least squares on the
    observed cells with alternating least squares. lam > 0 shrinks d towards 0.
    Returns d centred to mean 0 over the items."""
    X, E = _check(X, E)
    W = X.astype(float)
    n_i, n_j = W.sum(axis=1), W.sum(axis=0)
    Ez = np.where(X, E, 0.0)
    d = np.zeros(X.shape[1])
    den = n_j + lam
    safe = np.where(den > 0, den, 1.0)
    for _ in range(max_iter):
        a = (Ez - W * d[None, :]).sum(axis=1) / n_i
        d_new = np.where(den > 0, (Ez - W * a[:, None]).sum(axis=0) / safe, 0.0)
        if lam == 0:
            d_new -= d_new.mean()
        done = np.max(np.abs(d_new - d)) < tol
        d = d_new
        if done:
            break
    return d - d.mean()


def additive_shrunk(X, E):
    """Additive model with empirical-Bayes shrinkage of the item effects.

    lam = sigma2_error / sigma2_items, where sigma2_error comes from the residuals of the
    unpenalised fit and sigma2_items is the variance of the unpenalised item effects minus
    their average sampling variance (method of moments, floored at a small positive value).
    The sampling variance of d_j is approximated by sigma2_error / n_j * T/(T-1), where the factor
    accounts for the student effects being estimated from the same few items (T = mean items per student)."""
    X, E = _check(X, E)
    d0 = additive_ls(X, E)
    W = X.astype(float)
    a = (np.where(X, E, 0.0) - W * d0[None, :]).sum(axis=1) / W.sum(axis=1)
    resid = np.where(X, E - a[:, None] - d0[None, :], 0.0)
    dof = max(int(X.sum()) - X.shape[0] - X.shape[1] + 1, 1)
    s2_e = (resid ** 2).sum() / dof
    n_j = np.maximum(W.sum(axis=0), 1)
    T = W.sum(axis=1).mean()
    inflate = T / (T - 1) if T > 1 else 1.0
    s2_d = max(d0.var(ddof=1) - np.mean(s2_e / n_j) * inflate, 1e-9)
    return additive_ls(X, E, lam=s2_e / s2_d)


ESTIMATORS = {
    "no_correction": no_correction,
    "thesis": pairwise_thesis,
    "thesis_app": pairwise_thesis_app,
    "item_mean": item_mean,
    "additive": additive_ls,
    "additive_shrunk": additive_shrunk,
}


# --------------------------------------------------------------------------- assignments

def random_assignment(n: int, Q: int, T: int, rng):
    """Each student gets T distinct items uniformly at random."""
    if not 0 < T <= Q:
        raise ValueError("need 0 < T <= Q")
    X = np.zeros((n, Q), dtype=bool)
    for i in range(n):
        X[i, rng.choice(Q, T, replace=False)] = True
    return X


def redundancy_score(X):
    """Objective of the thesis: sum of squares of the strict lower triangle of X'X
    (how unevenly item pairs are co-assigned; lower is more even)."""
    C = X.T.astype(np.int64) @ X.astype(np.int64)
    return int(np.square(np.tril(C, -1)).sum())


def redundancy_lower_bound(n: int, Q: int, T: int) -> int:
    """Lower bound for redundancy_score: the n*T*(T-1)/2 co-assigned pairs split as evenly as possible
    (in integers) among the Q*(Q-1)/2 item pairs. It ignores whether such a split is realisable;
    it is attained by a balanced incomplete block design when one exists."""
    pairs = n * T * (T - 1) // 2
    cells = Q * (Q - 1) // 2
    base, rem = divmod(pairs, cells)
    return rem * (base + 1) ** 2 + (cells - rem) * base ** 2


def balanced_assignment(n: int, Q: int, T: int, rng, candidates: int = 300):
    """Greedy design: for each student, draw `candidates` random T-subsets and keep the one that adds
    the fewest already-used pairs (ties broken by least-used items, then at random).
    Fixes the 2022 heuristic, which kept the second-best candidate instead of the best."""
    if not 0 < T <= Q:
        raise ValueError("need 0 < T <= Q")
    X = np.zeros((n, Q), dtype=bool)
    C = np.zeros((Q, Q), dtype=np.int64)
    use = np.zeros(Q, dtype=np.int64)
    iu = np.triu_indices(T, 1)
    for i in range(n):
        cand = np.argsort(rng.random((candidates, Q)), axis=1)[:, :T]
        pair_cost = C[cand[:, iu[0]], cand[:, iu[1]]].sum(axis=1)
        use_cost = use[cand].sum(axis=1)
        best = cand[np.lexsort((use_cost, pair_cost))[0]]
        X[i, best] = True
        C[np.ix_(best, best)] += 1
        use[best] += 1
    return X
