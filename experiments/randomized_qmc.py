"""Experiment 4. Compare MC and randomly shifted Halton at equal cost.

At the project root, run python -m experiments.randomized_qmc --demo
for one example, or omit --demo for all dimensions, figures and tables.
"""

import argparse
import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from qmc.integrands import smooth_product, smooth_exact, smooth_variance
from qmc.integration import integrate
from qmc.randomization import random_shift, estimate_and_se
from qmc.sequences import first_primes, halton

BLUE, PURPLE, ORANGE = "#2563A6", "#8040AB", "#B9531B"
INK = "#172F46"


def replicates(points, R, seed):
    """Return two lists of R independent N-point integration estimates."""
    N, d = points.shape
    # Reuse the MC draws from Experiment 2. Use a separate stream for shifts.
    # Within each case the RNGs advance, so the R rows are independent.
    mc_rng = np.random.default_rng(seed)
    shift_rng = np.random.default_rng([seed, d, N])
    mc, rqmc = [], []

    for _ in range(R):
        mc_points = mc_rng.random((N, d))
        shifted_points = random_shift(points, shift_rng)
        mc.append(integrate(smooth_product, mc_points))
        rqmc.append(integrate(smooth_product, shifted_points))

    return np.asarray(mc), np.asarray(rqmc)


def style(ax):
    """Apply common styling to both randomized experiment figures."""
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#A1B1C0")
    ax.tick_params(length=0, colors="#364E62", labelsize=9.5, pad=6)
    ax.grid(color="#DFE6EC", lw=0.7)
    ax.set_axisbelow(True)


def save(fig, path):
    """Export a vector PDF with consistent metadata."""
    with plt.rc_context({"pdf.fonttype": 42}):
        fig.savefig(path, metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)
    return path


def plot_replicates(mc, rqmc, folder):
    """At d=2 and N=256 each marker is a complete integration estimate."""
    R = len(mc)
    x = np.arange(1, R + 1)
    fig, ax = plt.subplots(figsize=(9, 4.45))
    fig.subplots_adjust(top=.74, bottom=.15, left=.105, right=.97)
    style(ax)
    ax.scatter(x, mc, color=BLUE, s=34, label="MC", zorder=3)
    ax.scatter(x, rqmc, color=PURPLE, marker="D", s=28, label="Shifted Halton", zorder=4)
    ax.axhline(smooth_exact(2), color=ORANGE, linestyle="--", label="Exact integral (2.25)")
    ax.set_xticks([1, 5, 10, 15, 20, 25, 30])
    ax.set_xlim(.3, R + .7)
    ax.set_xlabel("Replicate, $r$", fontsize=11, color=INK)
    ax.set_ylabel("Integral estimate, $J_r$", fontsize=11, color=INK)
    fig.suptitle("30 independent estimates per method, 256 points each",
                 color=INK, fontsize=15, weight="semibold", y=.97)
    ax.legend(loc="lower center", bbox_to_anchor=(.5, 1.035), ncol=3, frameon=False)
    return save(fig, folder / "rqmc_replicates.pdf")


def plot_se(rows, folder):
    """Use absolute SE for both methods and a common function-evaluation budget."""
    fig, axes = plt.subplots(1, 2, figsize=(10.8, 5))
    fig.subplots_adjust(left=.09, right=.978, bottom=.17, top=.745, wspace=.24)
    for d, ax in zip((2, 10), axes):
        panel = [row for row in rows if row["d"] == d]
        cost = [row["budget"] for row in panel]
        ax.plot(cost, [r["mc_se"] for r in panel], "o-", color=BLUE, lw=2, ms=5, label="MC")
        ax.plot(cost, [r["rqmc_se"] for r in panel], "D-", color=PURPLE, lw=2, ms=4.5,
                label="Shifted Halton")
        ax.plot(cost, [r["mc_theory_se"] for r in panel], "--", color=ORANGE, lw=1.7,
                label="MC theory")
        ax.set_xscale("log", base=2)
        ax.set_yscale("log")
        ax.set_xticks(cost[::2], [f"{v:,}" for v in cost[::2]])
        ax.minorticks_off()
        ax.set_title(f"$d = {d}$", loc="left", pad=9, fontsize=13, color=INK)
        style(ax)
    fig.suptitle("Standard error at equal sampling budgets",
                 color=INK, y=.978, fontsize=16, weight="semibold")
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", bbox_to_anchor=(.5, .916),
               ncol=3, columnspacing=2.5, frameon=False, fontsize=10.5)
    fig.supxlabel("Total function evaluations per method, $RN$   ($R=30$)",
                  color=INK, fontsize=11, y=.035)
    fig.supylabel("Standard error of the mean", x=.011, y=.46, color=INK, fontsize=11)
    return save(fig, folder / "rqmc_comparison.pdf")


def run(output_dir="results", seed=20261129, demo=False):
    """Estimate mean and SE for each method using R groups of N points."""
    folder = Path(output_dir)
    folder.mkdir(parents=True, exist_ok=True)
    R = 30
    sizes = [256] if demo else [2**k for k in range(5, 16)]
    rows, raw, outputs = [], [], []

    for d in ([2] if demo else [2, 10]):
        # Generate the longest Halton sequence once. The first N rows are enough.
        points = np.asarray(halton(max(sizes), first_primes(d)))
        for N in sizes:
            mc, rqmc = replicates(points[:N], R, seed)
            mc_mean, mc_se = estimate_and_se(mc)
            rqmc_mean, rqmc_se = estimate_and_se(rqmc)
            print(f"d={d:2d} N={N:5d} budget={R*N:6d} | MC SE={mc_se:.6g} "
                  f"| RQMC SE={rqmc_se:.6g} | SE ratio={mc_se/rqmc_se:.2f}")
            if d == 2 and N == 256:
                outputs.append(plot_replicates(mc, rqmc, folder))
                for name, values in [("MC", mc), ("RQMC", rqmc)]:
                    mean, se = estimate_and_se(values)
                    print(f"  {name} first estimate={values[0]:.8f} mean={mean:.8f} "
                          f"SD={np.std(values, ddof=1):.8f} SE={se:.8f}")
                if demo:
                    return outputs

            # The known variance and integral are used only as benchmarks.
            rows.append(dict(d=d, N=N, R=R, budget=R*N, mc_mean=mc_mean,
                             rqmc_mean=rqmc_mean, mc_se=mc_se, rqmc_se=rqmc_se,
                             mc_theory_se=np.sqrt(smooth_variance(d)/(R*N)),
                             se_ratio=mc_se/rqmc_se, exact=smooth_exact(d)))
            for r in range(R):
                raw.append(dict(d=d, N=N, replicate=r+1, mc=mc[r], rqmc=rqmc[r]))

    outputs.append(plot_se(rows, folder))
    for filename, records in [("rqmc_results.csv", rows), ("rqmc_replicates.csv", raw)]:
        path = folder / filename
        with path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(records[0]))
            writer.writeheader()
            writer.writerows(records)
        outputs.append(path)
    return outputs


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--demo", action="store_true", help="Run only d=2, N=256.")
    args = parser.parse_args()
    for path in run(demo=args.demo):
        print("Saved", path.resolve())
