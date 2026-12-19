"""Experiment 3. Run python -m experiments.nonsmooth_convergence from the project root."""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from qmc.integrands import (
    smooth_product, smooth_exact, smooth_variance,
    nonsmooth, nonsmooth_exact, nonsmooth_variance,
)
from qmc.integration import integrate, relative_rmse
from qmc.sequences import halton, first_primes


def compare(func, exact, variance, mc_points, halton_points):
    """Measure the error of one N-point estimate, using repeated runs for MC."""
    N = len(halton_points)
    estimates = [integrate(func, points) for points in mc_points]
    mc_error = relative_rmse(estimates, exact)
    theory = np.sqrt(variance / N) / abs(exact)

    estimate = integrate(func, halton_points)
    halton_error = relative_rmse(estimate, exact)

    # Keep the signs to explain why doubling N can give a sharp dip.
    left = integrate(func, halton_points[:N // 2])
    right = integrate(func, halton_points[N // 2:])
    e1 = (left - exact) / exact
    e2 = (right - exact) / exact
    return mc_error, halton_error, theory, e1, e2


def run(output_dir="results", seed=20261129):
    """Compare smooth and kinked functions using identical inputs."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    table = output_dir / "nonsmooth_convergence.csv"
    figure = output_dir / "nonsmooth_convergence.pdf"

    runs = 30
    sizes = [2**k for k in range(5, 16)]
    cases = [
        ("Smooth", smooth_product, smooth_exact(2), smooth_variance(2)),
        ("Kink", nonsmooth, nonsmooth_exact(), nonsmooth_variance()),
    ]
    rows = {name: [] for name, *_ in cases}
    halton_points = np.asarray(halton(max(sizes), first_primes(2)))

    for N in sizes:
        # Match Experiment 2. Each N uses 30 independent groups of N points.
        # Both functions use exactly the same inputs. Different N share draws.
        rng = np.random.default_rng(seed)
        mc_points = rng.random((runs, N, 2))
        for name, func, exact, variance in cases:
            values = compare(func, exact, variance, mc_points, halton_points[:N])
            rows[name].append((N, *values))
            if name == "Kink" and N in [256, 8192]:
                print(f"N={N}  signed half-errors {values[3]:+.7%}, {values[4]:+.7%}"
                      f"  full relative error {values[1]:.7%}")

    with table.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["function", "N", "mc_relative_rmse", "halton_relative_rmse",
                         "mc_theory", "first_half_signed_relative_error",
                         "second_half_signed_relative_error"])
        for name, data in rows.items():
            for row in data:
                writer.writerow([name, *row])

    fig, axes = plt.subplots(1, 2, figsize=(10, 5.25))
    fig.subplots_adjust(left=.085, right=.975, bottom=.16, top=.74, wspace=.21)
    titles = [r"$(1+x)(1+y)$", r"$|x+y-1|$"]
    for ax, (name, data), formula in zip(axes, rows.items(), titles):
        n, mc, h, theory, e1, e2 = np.array(data).T
        for method, error in [("MC", mc), ("Halton", h)]:
            slope = np.polyfit(np.log(n), np.log(error), 1)[0]
            print(f"{name:6s}  {method:6s}  log-log slope {slope:.4f}")

        ax.plot(n, mc, "o-", color="#2B62A4", label=f"MC ({runs} runs)", lw=2, ms=5)
        ax.plot(n, h, "s-", color="#008064", label="Halton", lw=2, ms=5)
        ax.plot(n, theory, "--", color="#BF5018", label="MC theory", lw=1.7)
        ax.set_xscale("log", base=2)
        ax.set_yscale("log")
        ax.set_xlim(2**4.55, 2**15.45)
        ax.set_ylim(1.5e-6, .25)
        ax.set_xticks(sizes[::2], [f"{v:,}" for v in sizes[::2]])
        ax.minorticks_off()
        ax.tick_params(length=0, labelsize=9.5, pad=5, colors="#38526A")
        ax.grid(color="#DCE5EB", linewidth=.7)
        ax.set_axisbelow(True)
        ax.spines[["top", "right"]].set_visible(False)
        ax.spines[["bottom", "left"]].set_color("#9AAFBF")
        ax.set_title(name, loc="left", fontsize=13, weight="semibold", color="#152D43", pad=10)
        ax.set_title(formula, loc="right", fontsize=13, color="#152D43", pad=10)
        if name == "Kink":
            ax.annotate("$N=256$", (256, h[3]), xytext=(0, -22), textcoords="offset points",
                        ha="center", color="#00694F", fontsize=10)

    fig.suptitle("Integration error for two functions on the unit square",
                 fontsize=16, color="#152D43", weight="semibold", y=.977)
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, ncol=3, frameon=False, loc="upper center",
               bbox_to_anchor=(.5, .914), fontsize=10.5)
    fig.supxlabel("Points per estimate, $N$", y=.035, fontsize=11, color="#152D43")
    fig.supylabel("Relative RMSE", x=.009, y=.45, fontsize=11, color="#152D43")
    with plt.rc_context({"pdf.fonttype": 42}):
        fig.savefig(figure, metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)
    # A few adjacent prefixes reveal how local the low error at N=256 is.
    neighbors = output_dir / "nonsmooth_neighbors.csv"
    exact = nonsmooth_exact()
    with neighbors.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["N", "halton_estimate", "signed_relative_error"])
        for N in range(254, 259):
            estimate = integrate(nonsmooth, halton_points[:N])
            writer.writerow([N, estimate, (estimate - exact) / exact])
    return figure, table, neighbors


if __name__ == "__main__":
    for path in run():
        print("Saved", path.resolve())
