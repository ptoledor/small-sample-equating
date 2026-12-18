"""Build the figures and Markdown tables used in paper/paper.md from the CSVs in results/.

Usage: python make_figures.py
"""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

ROOT = Path(__file__).parent
RES = ROOT / "results"
FIG = ROOT / "paper" / "figures"
MAIN = ["thesis", "item_mean", "additive", "additive_shrunk"]
LABEL = {"thesis": "Thesis (one-step pairwise)", "item_mean": "Item mean (naive)",
         "additive": "Additive LS", "additive_shrunk": "Additive LS + shrinkage",
         "thesis_bonus_only": "Thesis, bonus only", "additive_shrunk_bonus_only": "Shrunk, bonus only"}
STYLE = {"thesis": dict(color="#c0392b", marker="o"), "item_mean": dict(color="#7f8c8d", marker="s"),
         "additive": dict(color="#2471a3", marker="^"), "additive_shrunk": dict(color="#1e8449", marker="D")}


def rel(df: pd.DataFrame, by: list[str], methods: list[str]) -> pd.DataFrame:
    g = df.groupby(by)[methods + ["no_correction"]].mean()
    return g[methods].div(g["no_correction"], axis=0)


def md_table(df: pd.DataFrame, fmt="{:.3f}") -> str:
    cols = [str(c) for c in df.columns]
    idx_name = " / ".join(str(n) for n in (df.index.names if df.index.names[0] else ["" ]))
    lines = ["| " + idx_name + " | " + " | ".join(cols) + " |", "|" + "---|" * (len(cols) + 1)]
    for idx, row in df.iterrows():
        key = " / ".join(map(str, idx)) if isinstance(idx, tuple) else str(idx)
        lines.append("| " + key + " | " + " | ".join(fmt.format(v) for v in row.values) + " |")
    return "\n".join(lines)


def main() -> None:
    FIG.mkdir(parents=True, exist_ok=True)
    sim = pd.read_csv(RES / "simulation_runs.csv")
    real = pd.read_csv(RES / "real_runs.csv")
    out = []

    # Figure 1: relative RMSE vs class size, one panel per generator
    r = rel(sim, ["generator", "students"], MAIN)
    fig, axes = plt.subplots(1, 3, figsize=(12, 3.8), sharey=True)
    for ax, gen in zip(axes, ["additive", "multiplicative", "irt"]):
        sub = r.loc[gen]
        for m in MAIN:
            ax.plot(sub.index, sub[m], label=LABEL[m], **STYLE[m])
        ax.set_xscale("log")
        ax.set_xticks(sub.index)
        ax.set_xticklabels(sub.index)
        ax.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
        ax.minorticks_off()
        ax.set_title(f"generator: {gen}")
        ax.set_xlabel("students")
        ax.grid(alpha=0.3)
    axes[0].set_ylabel("RMSE / RMSE without correction")
    axes[0].legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(FIG / "fig1_class_size.png", dpi=150)
    plt.close(fig)

    # Tables from the simulation
    out.append("## Table A. Simulation: RMSE relative to no correction, by generator\n")
    allm = MAIN + ["thesis_bonus_only", "additive_shrunk_bonus_only"]
    out.append(md_table(rel(sim, ["generator"], allm).T.rename(index=LABEL)))
    out.append("\n## Table B. Simulation: by class size (all generators)\n")
    out.append(md_table(rel(sim, ["students"], MAIN).rename(columns=LABEL)))
    out.append("\n## Table C. Simulation: by design\n")
    out.append(md_table(rel(sim, ["design"], MAIN).rename(columns=LABEL)))
    out.append("\n## Table D. Simulation: by noise level\n")
    out.append(md_table(rel(sim, ["noise"], MAIN).rename(columns=LABEL)))
    out.append("\n## Table E. Simulation: by items per student\n")
    out.append(md_table(rel(sim, ["items_per_student"], MAIN).rename(columns=LABEL)))
    cells = ["generator", "students", "bank_size", "items_per_student", "design", "noise"]
    cell_means = sim.groupby(cells)[MAIN + ["no_correction"]].mean()
    best = cell_means[MAIN].idxmin(axis=1)
    out.append("\n## Table F. Best of the four main methods per simulation cell, by noise level\n")
    wins = best.groupby(level="noise").value_counts().unstack(0).fillna(0).rename(index=LABEL)
    out.append(md_table(wins, fmt="{:.0f}"))
    out.append("\n## Table I. Relative RMSE by class size and noise level\n")
    out.append(md_table(rel(sim, ["students", "noise"], MAIN).rename(columns=LABEL)))
    cr = cell_means[MAIN].div(cell_means["no_correction"], axis=0)
    out.append("\n## Table J. Range of relative RMSE across the simulation cells\n")
    span = pd.DataFrame({"min": cr.min(), "max": cr.max(), "cells worse than no correction": (cr > 1).sum()})
    out.append(md_table(span.rename(index=LABEL), fmt="{:.3g}"))
    gap = cr["thesis"] - cr.min(axis=1)
    out.append("\n## Table K. Gap of the thesis estimator to the best method (relative RMSE points), by class size\n")
    out.append(md_table(gap.groupby(level="students").agg(["mean", "max"]) * 100, fmt="{:.1f}"))
    out.append("\n## Table L. Relative RMSE by design, by class size (thesis and shrunk)\n")
    out.append(md_table(rel(sim, ["students", "design"], ["thesis", "additive_shrunk"]).rename(columns=LABEL)))

    # Figure 2: real data, absolute RMSE by items per student (random design)
    rr = real[real.design == "random"].groupby("items_per_student")[["no_correction"] + MAIN].mean()
    fig, ax = plt.subplots(figsize=(6.5, 3.8))
    w = 0.16
    for k, m in enumerate(["no_correction"] + MAIN):
        ax.bar(rr.index + (k - 2) * w, rr[m], width=w, label=LABEL.get(m, "No correction"),
               color=STYLE.get(m, {"color": "#bbbbbb"})["color"])
    ax.set_xticks(rr.index)
    ax.set_xlabel("tests assigned per student (out of 5)")
    ax.set_ylabel("RMSE (grade points, 1-7 scale)")
    ax.legend(fontsize=8)
    ax.grid(axis="y", alpha=0.3)
    fig.tight_layout()
    fig.savefig(FIG / "fig3_real_data.png", dpi=150)
    plt.close(fig)

    out.append("\n## Table G. Real data: RMSE in grade points\n")
    cols = ["no_correction"] + MAIN + ["thesis_bonus_only", "additive_shrunk_bonus_only"]
    out.append(md_table(real.groupby(["items_per_student", "design"])[cols].mean().rename(
        columns={**LABEL, "no_correction": "No correction"})))
    sub = real[(real.items_per_student == 3) & (real.design == "random")]
    out.append("\n## Table H. Real data, 3 of 5 tests, random design: per-draw RMSE reduction vs no correction"
               " (mean of per-draw ratios; p2.5/p97.5 = spread over random assignments of this one dataset,"
               " not a confidence interval)\n")
    rows = []
    for m in cols[1:]:
        x = 1 - sub[m] / sub["no_correction"]
        rows.append((LABEL[m], x.mean(), x.quantile(0.025), x.quantile(0.975), (x > 0).mean()))
    h = pd.DataFrame(rows, columns=["method", "mean", "p2.5", "p97.5", "share better"]).set_index("method")
    out.append(md_table(h, fmt="{:.3f}"))

    import numpy as np
    import equating as eq
    rng = np.random.default_rng(1)
    out.append("\n## Table M. Share of random assignments with at least one item nobody answered\n")
    rows = []
    for n, Q, T in [(20, 10, 3), (20, 20, 3), (20, 20, 5), (45, 20, 3), (100, 20, 3)]:
        share = np.mean([(eq.random_assignment(n, Q, T, rng).sum(0) == 0).any() for _ in range(2000)])
        rows.append((f"n={n}, Q={Q}, T={T}", share))
    out.append(md_table(pd.DataFrame(rows, columns=["design", "share"]).set_index("design")))

    irt_section(out)
    (RES / "tables.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print((RES / "tables.md").read_text(encoding="utf-8"))


IRT_M = ["item_mean", "additive_shrunk", "irt_1pl", "irt_2pl", "auto"]
IRT_LABEL = {**LABEL, "irt_1pl": "IRT 1PL", "irt_2pl": "IRT 2PL", "auto": "Auto (cross-validated)",
             "oracle": "Better of shrunk / 2PL (oracle)"}
IRT_STYLE = {**STYLE, "irt_1pl": dict(color="#b9770e", marker="v"), "irt_2pl": dict(color="#6c3483", marker="P"),
             "auto": dict(color="black", marker="x", linestyle="--")}


def irt_section(out: list[str]) -> None:
    """Figure 2 and Tables N-Q from results/irt_runs.csv (simulate_irt.py)."""
    df = pd.read_csv(RES / "irt_runs.csv")
    df["oracle"] = df[["additive_shrunk", "irt_2pl"]].min(axis=1)
    key = ["generator", "responses_per_item"]
    r = rel(df, key, IRT_M + ["oracle"])
    rd = rel(df, ["generator", "bank_size", "responses_per_item"], IRT_M)
    fig, axes = plt.subplots(1, 3, figsize=(12, 3.8), sharey=True)
    for ax, gen in zip(axes, ["additive", "multiplicative", "irt"]):
        for Q, ls in ((20, "-"), (40, ":")):
            sub = rd.loc[(gen, Q)]
            for m in IRT_M:
                style = {**IRT_STYLE[m], "linestyle": ls}
                ax.plot(sub.index, sub[m], label=IRT_LABEL[m] if Q == 20 else None, **style)
        ax.set_xscale("log")
        ax.set_xticks([2, 5, 10, 25, 75, 250])
        ax.set_xticklabels([2, 5, 10, 25, 75, 250])
        ax.minorticks_off()
        ax.set_ylim(0.3, 1.15)
        ax.set_title(f"generator: {gen}")
        ax.set_xlabel("responses per item")
        ax.grid(alpha=0.3)
    axes[0].set_ylabel("RMSE / RMSE without correction")
    axes[0].legend(fontsize=8)
    fig.text(0.5, 0.005, "responses per item = students × items per student / bank size. Solid: 20 items, 5 per student; dotted: 40 items, 4 per student. Both noise levels averaged.",
             ha="center", fontsize=8)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(FIG / "fig2_irt.png", dpi=150)
    plt.close(fig)

    out.append("\n## Table N. IRT comparison: relative RMSE by generator and responses per item (both noise levels)\n")
    out.append(md_table(r.rename(columns=IRT_LABEL)))
    out.append("\n## Table O. IRT comparison: relative RMSE by generator, noise and responses per item\n")
    out.append(md_table(rel(df, ["generator", "noise", "responses_per_item"],
                            ["item_mean", "additive_shrunk", "irt_2pl", "auto", "oracle"]).rename(columns=IRT_LABEL)))
    out.append("\n## Table P. Share of runs where the automatic choice picked the 2PL model\n")
    share = df.assign(pick=df["auto_choice"].eq("2pl")).groupby(key)["pick"].mean().unstack("generator")
    out.append(md_table(share, fmt="{:.2f}"))
    out.append("\n## Table Q. IRT comparison: overall relative RMSE by generator\n")
    out.append(md_table(rel(df, ["generator"], ["thesis", *IRT_M, "oracle"]).rename(columns=IRT_LABEL)))


if __name__ == "__main__":
    main()
