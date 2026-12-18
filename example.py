"""Worked example: correct the scores of one simulated question-bank exam and check against the truth.

Usage: python example.py [scenario]      (default: small_additive; see data/simulated/)

Input format (what you would prepare from your own exam): a long table with columns
student, item, score, one row per answered item. Students and items can be any labels.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

import equating as eq

ROOT = Path(__file__).parent


def from_long(df: pd.DataFrame):
    """Long table (student, item, score) -> X (assigned), E (scores), student labels, item labels."""
    wide = df.pivot(index="student", columns="item", values="score")
    X = wide.notna().to_numpy()
    E = wide.to_numpy(float)
    return X, E, wide.index, wide.columns


def main(scenario: str = "small_additive") -> None:
    folder = ROOT / "data" / "simulated" / scenario
    X, E, students, items = from_long(pd.read_csv(folder / "observed.csv"))
    truth = pd.read_csv(folder / "truth.csv").set_index("student").loc[students, "true_mean"].to_numpy()

    # 1) diagnostic: how much could any correction gain? (Section 7 of the paper)
    d = eq.additive_ls(X, E)
    a = np.where(X, E - d[None, :], 0).sum(1) / X.sum(1)
    resid = np.where(X, E - a[:, None] - d[None, :], 0.0)
    dof = X.sum() - X.shape[0] - X.shape[1] + 1
    s_e = np.sqrt((resid ** 2).sum() / dof)
    T = X.sum(1).mean()
    # remove the estimation noise from the spread of the estimated item effects (method of moments)
    s2_d = max(d.var(ddof=1) - np.mean(s_e ** 2 / X.sum(0)) * T / (T - 1), 0.0)
    rho = np.sqrt(s_e ** 2 / (s2_d + s_e ** 2))
    print(f"{scenario}: {X.shape[0]} students, {X.shape[1]} items, {T:.0f} per student")
    print(f"item-effect sd ~ {np.sqrt(s2_d):.2f}, residual sd ~ {s_e:.2f}, "
          f"best attainable relative error ~ {rho:.2f}  (1.00 = nothing to gain)")

    # 2) correct with each method and compare with the truth (only possible with simulated data)
    out = pd.DataFrame({"student": students, "observed": eq.correct_scores(X, E, np.zeros(X.shape[1])),
                        "true_mean": truth})
    for name in ("thesis", "item_mean", "additive_shrunk"):
        out[name] = eq.correct_scores(X, E, eq.ESTIMATORS[name](X, E), clip=(0, 100))
    rmse = {c: float(np.sqrt(np.mean((out[c] - out["true_mean"]) ** 2))) for c in out.columns[1:] if c != "true_mean"}
    print("RMSE vs true mean:", {k: round(v, 2) for k, v in rmse.items()})
    print(out.round(1).head(10).to_string(index=False))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "small_additive")
