"""Simulation study: which estimator best recovers the full-information mean score.

Data generators (item scores on 0-100):
  additive        : a[i] + d[j]                  (the model behind the method; favourable case)
  multiplicative  : 100 * r[i] * f[j]            (the generator used in the 2022 thesis)
  irt             : 100 * logistic(1.7 a_j (theta_i - b_j)), 2PL-like expected score
                                                 (non-linear, item-specific discrimination)
Gaussian noise is added and scores are clipped to [0, 100].
The target for each student is the mean of their noisy scores over ALL items.

Usage:  python simulate.py [reps] [seed]
Writes: results/simulation_runs.csv, results/simulation_summary.csv
"""
from __future__ import annotations

import itertools
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

import equating as eq

RESULTS = Path(__file__).parent / "results"
FACTORS = ["generator", "students", "bank_size", "items_per_student", "design", "noise"]
GRID = dict(
    generator=["additive", "multiplicative", "irt"],
    students=[20, 45, 100, 300],
    bank_size=[10, 20],
    items_per_student=[3, 5],
    design=["random", "balanced"],
    noise=[5, 15],
)


def generate(generator: str, n: int, Q: int, noise: float, rng) -> np.ndarray:
    if generator == "additive":
        s = rng.normal(60, 12, n)[:, None] + rng.normal(0, 10, Q)[None, :]
    elif generator == "multiplicative":
        s = 100 * rng.uniform(0.3, 1.0, n)[:, None] * rng.uniform(0.45, 1.0, Q)[None, :]
    elif generator == "irt":
        th, b, a = rng.normal(0, 1, n), rng.normal(0, 0.8, Q), rng.lognormal(0, 0.35, Q)
        s = 100 / (1 + np.exp(-1.7 * a[None, :] * (th[:, None] - b[None, :])))
    else:
        raise ValueError(generator)
    return np.clip(s + rng.normal(0, noise, (n, Q)), 0, 100)


def one_run(generator, n, Q, T, design, noise, rng) -> dict:
    E = generate(generator, n, Q, noise, rng)
    target = E.mean(axis=1)
    assign = eq.balanced_assignment if design == "balanced" else eq.random_assignment
    X = assign(n, Q, T, rng)
    out = {}
    for name, f in eq.ESTIMATORS.items():
        d = f(X, E)
        for bonus in (False, True):
            if bonus and name not in ("thesis", "additive_shrunk"):
                continue
            c = eq.correct_scores(X, E, d, bonus_only=bonus, clip=(0, 100))
            out[name + ("_bonus_only" if bonus else "")] = float(np.sqrt(np.mean((c - target) ** 2)))
    return out


def main(reps: int = 200, seed: int = 2026) -> None:
    rng = np.random.default_rng(seed)
    rows, t0 = [], time.time()
    for combo in itertools.product(*GRID.values()):
        cfg = dict(zip(FACTORS, combo))
        if cfg["items_per_student"] >= cfg["bank_size"]:
            continue
        for r in range(reps):
            row = one_run(cfg["generator"], cfg["students"], cfg["bank_size"], cfg["items_per_student"],
                          cfg["design"], cfg["noise"], rng)
            row.update(cfg, rep=r)
            rows.append(row)
    df = pd.DataFrame(rows)
    RESULTS.mkdir(exist_ok=True)
    df.to_csv(RESULTS / "simulation_runs.csv", index=False)
    methods = [c for c in df.columns if c not in FACTORS + ["rep"]]
    df.groupby(FACTORS)[methods].mean().reset_index().to_csv(RESULTS / "simulation_summary.csv", index=False)
    g = df.groupby("generator")[methods].mean()
    print(f"{len(df)} runs in {time.time() - t0:.0f} s. Mean RMSE / mean RMSE without correction (lower is better):")
    print(g.div(g["no_correction"], axis=0).round(3).T.to_string())


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 200, int(sys.argv[2]) if len(sys.argv) > 2 else 2026)
