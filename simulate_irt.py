"""Simulation: when does a traditional IRT model beat the simple item-level corrections?

The key quantity is the number of responses per item, r = students x items_per_student / bank_size.
Grid: generator {irt, additive, multiplicative} x students {20, 30, 45, 100, 300, 1000}
      x (bank_size, items_per_student) {(20, 5), (40, 4)} x noise {5, 15}; random assignment.
This gives r from 2 to 250. Methods: no correction, item mean, additive LS, shrunk additive, thesis,
IRT 1PL (common slope), IRT 2PL (item slopes) and 'auto' (cross-validated choice between the shrunk
additive fit and the 2PL), see irt.py.

Usage: python simulate_irt.py [reps=200] [seed=2027]
Writes results/irt_runs.csv and results/irt_summary.csv.
"""
from __future__ import annotations

import itertools
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np
import pandas as pd

import equating as eq
import irt
from simulate import generate

RESULTS = Path(__file__).parent / "results"
FACTORS = ["generator", "students", "bank_size", "items_per_student", "noise"]
GRID = dict(
    generator=["irt", "additive", "multiplicative"],
    students=[20, 30, 45, 100, 300, 1000],
    design=[(20, 5), (40, 4)],
    noise=[5, 15],
)
LINEAR = ("item_mean", "additive", "additive_shrunk", "thesis")


def one_run(task):
    gen, n, (Q, T), noise, rep, seed = task
    rng = np.random.default_rng([seed, rep, n, Q, int(noise), ["irt", "additive", "multiplicative"].index(gen)])
    E = generate(gen, n, Q, noise, rng)
    target = E.mean(axis=1)
    X = eq.random_assignment(n, Q, T, rng)
    rmse = lambda c: float(np.sqrt(np.mean((c - target) ** 2)))  # noqa: E731
    row = dict(generator=gen, students=n, bank_size=Q, items_per_student=T, noise=noise, rep=rep,
               responses_per_item=n * T / Q)
    row["no_correction"] = rmse(eq.correct_scores(X, E, np.zeros(Q)))
    for m in LINEAR:
        row[m] = rmse(eq.correct_scores(X, E, eq.ESTIMATORS[m](X, E), clip=(0, 100)))
    for m in ("1pl", "2pl"):
        row["irt_" + m] = rmse(irt.corrected_scores(X, E, m))
    c, chosen = irt.auto_corrected_scores(X, E, rng)
    row["auto"], row["auto_choice"] = rmse(c), chosen
    return row


def main(reps: int = 200, seed: int = 2027) -> None:
    tasks = [(g, n, d, s, r, seed) for g, n, d, s in itertools.product(*GRID.values()) for r in range(reps)]
    t0 = time.time()
    with Pool() as pool:
        rows = pool.map(one_run, tasks, chunksize=4)
    df = pd.DataFrame(rows)
    RESULTS.mkdir(exist_ok=True)
    df.to_csv(RESULTS / "irt_runs.csv", index=False)
    methods = ["no_correction", *LINEAR, "irt_1pl", "irt_2pl", "auto"]
    summ = df.groupby(FACTORS + ["responses_per_item"])[methods].mean().reset_index()
    summ.to_csv(RESULTS / "irt_summary.csv", index=False)
    g = df.groupby(["generator", "responses_per_item"])[methods].mean()
    print(f"{len(df)} runs in {time.time() - t0:.0f} s. Mean RMSE / mean RMSE without correction:")
    print(g.div(g["no_correction"], axis=0).drop(columns="no_correction").round(3).to_string())


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 200, int(sys.argv[2]) if len(sys.argv) > 2 else 2027)
