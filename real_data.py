"""Validation on real grades with full information.

All 45 students of one course sat all five tests (Chilean 1.0-7.0 scale). We emulate a question bank:
each student is "assigned" only T of the five tests, scores are corrected with each estimator and
compared with the student's true mean over the five tests.

Usage:  python real_data.py [reps] [seed]
Writes: results/real_runs.csv, results/real_summary.csv
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

import equating as eq

ROOT = Path(__file__).parent
RESULTS = ROOT / "results"


def load() -> np.ndarray:
    return pd.read_csv(ROOT / "data" / "course_grades.csv").to_numpy(float)


def describe(E: np.ndarray) -> dict:
    """Variance decomposition under the additive model fitted to the complete matrix."""
    X = np.ones_like(E, dtype=bool)
    d = eq.additive_ls(X, E)
    a = E.mean(axis=1)
    resid = E - a[:, None] - d[None, :]
    return dict(students=E.shape[0], tests=E.shape[1], test_means=E.mean(axis=0).round(2).tolist(),
                sd_test_effect=float(d.std(ddof=1)), sd_student=float(a.std(ddof=1)),
                sd_residual=float(np.sqrt((resid ** 2).sum() / ((E.shape[0] - 1) * (E.shape[1] - 1)))))


def main(reps: int = 2000, seed: int = 2026) -> None:
    E = load()
    n, Q = E.shape
    target = E.mean(axis=1)
    rng = np.random.default_rng(seed)
    rows = []
    for T in (2, 3, 4):
        for design in ("random", "balanced"):
            assign = eq.balanced_assignment if design == "balanced" else eq.random_assignment
            for r in range(reps):
                X = assign(n, Q, T, rng)
                row = dict(items_per_student=T, design=design, rep=r)
                for name, f in eq.ESTIMATORS.items():
                    d = f(X, E)
                    for bonus in (False, True):
                        if bonus and name == "no_correction":
                            continue
                        c = eq.correct_scores(X, E, d, bonus_only=bonus, clip=(1, 7))
                        row[name + ("_bonus_only" if bonus else "")] = float(np.sqrt(np.mean((c - target) ** 2)))
                rows.append(row)
    df = pd.DataFrame(rows)
    RESULTS.mkdir(exist_ok=True)
    df.to_csv(RESULTS / "real_runs.csv", index=False)
    methods = [c for c in df.columns if c not in ("items_per_student", "design", "rep")]
    df.groupby(["items_per_student", "design"])[methods].mean().to_csv(RESULTS / "real_summary.csv")

    print(describe(E))
    print("\nRMSE in grade points:")
    print(df.groupby(["items_per_student", "design"])[methods].mean().round(3).T.to_string())
    sub = df[(df.items_per_student == 3) & (df.design == "random")]
    print("\nT=3, random design: relative RMSE reduction vs no correction (2.5-97.5 percentiles over draws)")
    for m in methods[1:]:
        rel = 1 - sub[m] / sub["no_correction"]
        lo, hi = np.percentile(rel, [2.5, 97.5])
        print(f"  {m:28s} mean {rel.mean():6.1%}  [{lo:6.1%}, {hi:6.1%}]  better in {np.mean(rel > 0):5.1%} of draws")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 2000, int(sys.argv[2]) if len(sys.argv) > 2 else 2026)
