import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import equating as eq  # noqa: E402


def additive_data(n=40, Q=8, T=4, seed=0, noise=0.0):
    rng = np.random.default_rng(seed)
    a = rng.normal(60, 10, n)
    d = rng.normal(0, 8, Q)
    d -= d.mean()
    E = a[:, None] + d[None, :] + rng.normal(0, noise, (n, Q))
    X = eq.random_assignment(n, Q, T, rng)
    return X, E, d


def test_additive_recovers_item_effects_without_noise():
    X, E, d = additive_data()
    np.testing.assert_allclose(eq.additive_ls(X, E), d, atol=1e-6)


def test_additive_correction_is_exact_without_noise():
    X, E, d = additive_data()
    np.testing.assert_allclose(eq.correct_scores(X, E, eq.additive_ls(X, E)), E.mean(axis=1), atol=1e-6)


def test_thesis_exact_in_complete_design():
    # everyone answers everything: including the self-comparison makes the average exactly d
    X, E, d = additive_data(T=8)
    np.testing.assert_allclose(eq.pairwise_thesis(X, E), d, atol=1e-9)


def test_thesis_equals_one_als_step():
    X, E, _ = additive_data(noise=3, seed=5)
    one = eq.additive_ls(X, E, max_iter=1)
    th = eq.pairwise_thesis(X, E)
    np.testing.assert_allclose(th - th.mean(), one, atol=1e-9)


def test_thesis_equals_mean_of_deviations_from_student_mean():
    X, E, _ = additive_data(noise=3, seed=6)
    obs = np.where(X, E, 0).sum(1) / X.sum(1)
    expected = np.array([(E[X[:, j], j] - obs[X[:, j]]).mean() for j in range(X.shape[1])])
    np.testing.assert_allclose(eq.pairwise_thesis(X, E), expected, atol=1e-9)


def test_thesis_app_inflates_by_n_over_n_minus_1():
    X, E, d = additive_data(T=8)
    n = 40 * 8  # comparisons per item in the complete design
    np.testing.assert_allclose(eq.pairwise_thesis_app(X, E), d * n / (n - 1), atol=1e-9)


def test_no_correction_returns_observed_means():
    X, E, _ = additive_data()
    obs = np.where(X, E, 0).sum(1) / X.sum(1)
    np.testing.assert_allclose(eq.correct_scores(X, E, eq.no_correction(X, E)), obs)


def test_bonus_only_never_lowers():
    X, E, _ = additive_data(noise=5)
    d = eq.additive_ls(X, E)
    obs = eq.correct_scores(X, E, np.zeros_like(d))
    assert (eq.correct_scores(X, E, d, bonus_only=True) >= obs - 1e-12).all()


def test_shrunk_is_smaller_than_unpenalised():
    X, E, _ = additive_data(noise=10, seed=3)
    assert np.abs(eq.additive_shrunk(X, E)).sum() <= np.abs(eq.additive_ls(X, E)).sum() + 1e-9


def test_unanswered_item_gives_finite_effects():
    X, E, _ = additive_data(noise=2, seed=4)
    X[:, 0] = False
    X[:, 1] = True  # keep every student with at least one item
    for f in eq.ESTIMATORS.values():
        d = f(X, E)
        assert np.isfinite(d).all()


def test_balanced_beats_random_and_respects_bound():
    rng = np.random.default_rng(1)
    n, Q, T = 45, 10, 4
    bal = np.mean([eq.redundancy_score(eq.balanced_assignment(n, Q, T, rng)) for _ in range(5)])
    rnd = np.mean([eq.redundancy_score(eq.random_assignment(n, Q, T, rng)) for _ in range(5)])
    assert eq.redundancy_lower_bound(n, Q, T) <= bal < rnd


def test_lower_bound_attained_by_complete_design():
    X = np.ones((7, 5), dtype=bool)
    assert eq.redundancy_score(X) == eq.redundancy_lower_bound(7, 5, 5)


def test_every_student_gets_T_items():
    rng = np.random.default_rng(2)
    assert (eq.balanced_assignment(30, 9, 3, rng).sum(1) == 3).all()
    assert (eq.random_assignment(30, 9, 3, rng).sum(1) == 3).all()


def test_example_datasets_are_consistent():
    import pandas as pd
    import example
    root = Path(__file__).resolve().parents[1] / "data" / "simulated"
    for folder in sorted(p for p in root.iterdir() if p.is_dir()):
        X, E, students, _ = example.from_long(pd.read_csv(folder / "observed.csv"))
        full = pd.read_csv(folder / "scores_full.csv").pivot(index="student", columns="item", values="score")
        truth = pd.read_csv(folder / "truth.csv").set_index("student")["true_mean"]
        np.testing.assert_allclose(full.mean(axis=1).loc[students], truth.loc[students], atol=1e-3)
        np.testing.assert_allclose(E[X], full.to_numpy()[X])
        assert len(set(X.sum(1))) == 1


def test_rejects_missing_scores_and_bad_shapes():
    X, E, _ = additive_data()
    with pytest.raises(ValueError):
        eq.additive_ls(X, E[:, :-1])
    E2 = E.copy()
    E2[X] = np.nan
    with pytest.raises(ValueError):
        eq.additive_ls(X, E2)
