"""Generate example question-bank datasets with known ground truth.

Each dataset is a complete (students x items) score matrix, i.e. what every student would have scored on
every item, plus one question-bank assignment of T items per student. A method sees only the assigned
cells and should recover each student's full-information mean (the `true_mean` column).

Scenarios (0-100 points per item, noise sd in parentheses):
  small_additive      30 students, 12 items, 4 per student  (additive model, noise 8)
  small_noisy         30 students, 12 items, 4 per student  (additive model, noise 20)
  medium_irt          60 students, 20 items, 5 per student  (2PL-type logistic, noise 8)
  medium_multiplicative 60 students, 20 items, 5 per student (thesis generator, noise 8)
  large_irt           300 students, 30 items, 6 per student (2PL-type logistic, noise 8)

Files per scenario, in data/simulated/<scenario>/:
  scores_full.csv  student, item, score         (all cells: ground truth, hidden from the method)
  observed.csv     student, item, score         (only the assigned cells: what a teacher would see)
  truth.csv        student, true_mean           (target: mean over all items)
  item_effects.csv item, true_item_effect       (only for the additive scenarios, where it is defined)
And data/simulated/rmse_by_method.csv: RMSE of every estimator on each dataset (one draw, illustrative).

Usage: python make_datasets.py
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

import equating as eq

OUT = Path(__file__).parent / "data" / "simulated"
SCENARIOS = {
    "small_additive": dict(gen="additive", n=30, Q=12, T=4, noise=8, seed=101),
    "small_noisy": dict(gen="additive", n=30, Q=12, T=4, noise=20, seed=102),
    "medium_irt": dict(gen="irt", n=60, Q=20, T=5, noise=8, seed=103),
    "medium_multiplicative": dict(gen="multiplicative", n=60, Q=20, T=5, noise=8, seed=104),
    "large_irt": dict(gen="irt", n=300, Q=30, T=6, noise=8, seed=105),
}


def generate(gen: str, n: int, Q: int, noise: float, rng):
    """Return (scores, item_effect or None). Same generators as simulate.py."""
    effect = None
    if gen == "additive":
        a = rng.normal(60, 12, n)
        d = rng.normal(0, 10, Q)
        d -= d.mean()
        s, effect = a[:, None] + d[None, :], d
    elif gen == "multiplicative":
        s = 100 * rng.uniform(0.3, 1.0, n)[:, None] * rng.uniform(0.45, 1.0, Q)[None, :]
    elif gen == "irt":
        th, b, a = rng.normal(0, 1, n), rng.normal(0, 0.8, Q), rng.lognormal(0, 0.35, Q)
        s = 100 / (1 + np.exp(-1.7 * a[None, :] * (th[:, None] - b[None, :])))
    else:
        raise ValueError(gen)
    return np.clip(s + rng.normal(0, noise, (n, Q)), 0, 100).round(1), effect


def to_long(E, X=None):
    n, Q = E.shape
    i, j = np.meshgrid(np.arange(n), np.arange(Q), indexing="ij")
    df = pd.DataFrame({"student": i.ravel() + 1, "item": j.ravel() + 1, "score": E.ravel()})
    if X is not None:
        df = df[X.ravel()]
    return df.reset_index(drop=True)


def main() -> None:
    rows = []
    for name, c in SCENARIOS.items():
        rng = np.random.default_rng(c["seed"])
        E, effect = generate(c["gen"], c["n"], c["Q"], c["noise"], rng)
        X = eq.balanced_assignment(c["n"], c["Q"], c["T"], rng)
        d = OUT / name
        d.mkdir(parents=True, exist_ok=True)
        to_long(E).to_csv(d / "scores_full.csv", index=False)
        to_long(E, X).to_csv(d / "observed.csv", index=False)
        pd.DataFrame({"student": np.arange(c["n"]) + 1, "true_mean": E.mean(axis=1).round(3)}).to_csv(
            d / "truth.csv", index=False)
        if effect is not None:
            pd.DataFrame({"item": np.arange(c["Q"]) + 1, "true_item_effect": effect.round(3)}).to_csv(
                d / "item_effects.csv", index=False)
        target = E.mean(axis=1)
        res = dict(scenario=name, students=c["n"], items=c["Q"], per_student=c["T"], generator=c["gen"],
                   noise=c["noise"])
        for m, f in eq.ESTIMATORS.items():
            corr = eq.correct_scores(X, E, f(X, E), clip=(0, 100))
            res[m] = round(float(np.sqrt(np.mean((corr - target) ** 2))), 3)
        rows.append(res)
    summary = pd.DataFrame(rows)
    summary.to_csv(OUT / "rmse_by_method.csv", index=False)
    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()
