"""Item response models for continuous item scores, used as the 'traditional' benchmark.

Model (scores rescaled to y = (E - low) / (high - low), in [0, 1]):
    y_ij = sigmoid(a_j * (theta_i - b_j)) + error

  '1pl' : one common slope a for all items (Rasch-like)
  '2pl' : item-specific slopes a_j

Fitted by penalised least squares (maximum a posteriori with Gaussian errors) on the observed cells,
with priors theta ~ N(0, 1), b ~ N(0, 2^2), log a ~ N(0, 0.5^2). The error variance is re-estimated
once from the residuals and the fit is repeated.

The corrected score of a student is the full-information mean estimated by imputation:
observed scores are kept and each unanswered item is replaced by the model's predicted score.
"""
from __future__ import annotations

import numpy as np
from scipy.optimize import minimize
from scipy.special import expit

SD_THETA, SD_B, SD_LOGA = 1.0, 2.0, 0.5


def _unpack(p, n, Q, model):
    theta, b = p[:n], p[n:n + Q]
    loga = p[n + Q:] if model == "2pl" else np.full(Q, p[n + Q])
    return theta, b, loga


def _objective(p, Y, M, n, Q, model, s2):
    theta, b, loga = _unpack(p, n, Q, model)
    a = np.exp(loga)
    diff = theta[:, None] - b[None, :]
    mu = expit(a[None, :] * diff)
    r = np.where(M, mu - Y, 0.0)
    loss = (r ** 2).sum() / s2
    dz = 2.0 * r * mu * (1.0 - mu) / s2                  # d loss / d z, z = a (theta - b)
    g_theta = (dz * a[None, :]).sum(axis=1) + 2 * theta / SD_THETA ** 2
    g_b = -(dz * a[None, :]).sum(axis=0) + 2 * b / SD_B ** 2
    g_loga_items = (dz * a[None, :] * diff).sum(axis=0)
    loss += (theta ** 2).sum() / SD_THETA ** 2 + (b ** 2).sum() / SD_B ** 2
    if model == "2pl":
        loss += (loga ** 2).sum() / SD_LOGA ** 2
        g_loga = g_loga_items + 2 * loga / SD_LOGA ** 2
    else:
        loss += loga[0] ** 2 / SD_LOGA ** 2
        g_loga = np.array([g_loga_items.sum() + 2 * loga[0] / SD_LOGA ** 2])
    return loss, np.concatenate([g_theta, g_b, g_loga])


def fit(X, E, model: str = "2pl", low: float = 0.0, high: float = 100.0, max_iter: int = 500):
    """Fit the model. Returns dict with theta, b, a and the predicted score matrix (original scale)."""
    if model not in ("1pl", "2pl"):
        raise ValueError("model must be '1pl' or '2pl'")
    M = np.asarray(X, dtype=bool)
    E = np.asarray(E, dtype=float)
    if M.shape != E.shape:
        raise ValueError("X and E must have the same shape")
    if high <= low:
        raise ValueError("high must be greater than low")
    n, Q = M.shape
    Y = np.clip((np.where(M, E, 0.0) - low) / (high - low), 0.0, 1.0)
    # start: theta from standardised student means, b from item means
    sm = np.where(M, Y, 0).sum(1) / np.maximum(M.sum(1), 1)
    im = np.where(M, Y, 0).sum(0) / np.maximum(M.sum(0), 1)
    lg = lambda v: np.log(np.clip(v, 0.02, 0.98) / (1 - np.clip(v, 0.02, 0.98)))  # noqa: E731
    theta0 = lg(sm)
    theta0 = (theta0 - theta0.mean()) / (theta0.std() + 1e-9)
    b0 = -lg(im)
    b0 -= b0.mean()
    p = np.concatenate([theta0, b0, np.zeros(Q if model == "2pl" else 1)])
    s2 = 0.01
    for _ in range(2):
        res = minimize(_objective, p, args=(Y, M, n, Q, model, s2), jac=True, method="L-BFGS-B",
                       options=dict(maxiter=max_iter))
        p = res.x
        theta, b, loga = _unpack(p, n, Q, model)
        mu = expit(np.exp(loga)[None, :] * (theta[:, None] - b[None, :]))
        # residual degrees of freedom, floored at half the observations: with nearly as many parameters as
        # observations the plain formula explodes and the priors would swamp the data
        n_obs = int(M.sum())
        dof = max(n_obs - n - (2 * Q if model == "2pl" else Q + 1), n_obs / 2, 1)
        s2 = max(float((np.where(M, mu - Y, 0.0) ** 2).sum() / dof), 1e-6)
    return dict(theta=theta, b=b, a=np.exp(loga), predicted=low + (high - low) * mu, converged=bool(res.success))


def corrected_scores(X, E, model: str = "2pl", low: float = 0.0, high: float = 100.0):
    """Full-information mean by imputation: observed scores kept, unanswered items predicted."""
    M = np.asarray(X, dtype=bool)
    E = np.asarray(E, dtype=float)
    pred = fit(M, E, model, low, high)["predicted"]
    return np.where(M, E, pred).mean(axis=1)


def choose_model(X, E, rng=None, folds: int = 5, low: float = 0.0, high: float = 100.0,
                 min_responses_per_item: float = 0.0) -> str:
    """Pick 'additive' (shrunk additive fit) or '2pl' by K-fold cross-validation on the observed cells.

    Items nobody answered are left out of the comparison. Each student's cells are spread over different folds,
    and a held-out cell is scored only if its student and its item both keep at least one training cell.
    If the average number of responses per item is below `min_responses_per_item`, 'additive' is returned
    without cross-validation (default 0: always cross-validate).
    """
    from equating import additive_shrunk  # local import avoids a circular import
    M = np.asarray(X, dtype=bool)
    E = np.asarray(E, dtype=float)
    keep = M.any(axis=0)
    M, E = M[:, keep], E[:, keep]
    if M.shape[1] < 2 or M.sum() / M.shape[1] < min_responses_per_item:
        return "additive"
    rng = np.random.default_rng(0) if rng is None else rng
    obs = np.argwhere(M)  # row-major: each student's cells are contiguous
    fold = np.empty(len(obs), dtype=int)
    start = 0
    for t in M.sum(1):
        fold[start:start + t] = (rng.integers(folds) + rng.permutation(t)) % folds
        start += t
    err = {"additive": 0.0, "2pl": 0.0}
    scored = 0
    for k in range(folds):
        held = obs[fold == k]
        Mt = M.copy()
        Mt[held[:, 0], held[:, 1]] = False
        ok = (Mt.sum(1)[held[:, 0]] > 0) & (Mt.sum(0)[held[:, 1]] > 0)
        held = held[ok]
        if len(held) == 0:
            continue
        scored += len(held)
        rows = Mt.any(axis=1)
        d = additive_shrunk(Mt[rows], E[rows])
        a = np.zeros(M.shape[0])
        a[rows] = np.where(Mt[rows], E[rows] - d[None, :], 0).sum(1) / Mt[rows].sum(1)
        p2 = np.zeros(M.shape)
        p2[rows] = fit(Mt[rows], E[rows], "2pl", low, high)["predicted"]
        pred = {"additive": a[:, None] + d[None, :], "2pl": p2}
        for m in err:
            err[m] += float(((pred[m][held[:, 0], held[:, 1]] - E[held[:, 0], held[:, 1]]) ** 2).sum())
    if scored == 0:
        return "additive"
    return min(err, key=err.get)


def auto_corrected_scores(X, E, rng=None, low: float = 0.0, high: float = 100.0):
    """Corrected means using the model picked by choose_model. Returns (scores, chosen model)."""
    from equating import additive_shrunk, correct_scores
    model = choose_model(X, E, rng, low=low, high=high)
    if model == "additive":
        return correct_scores(X, E, additive_shrunk(X, E), clip=(low, high)), model
    return corrected_scores(X, E, "2pl", low, high), model
