"""Run from the project root with python -m experiments.smooth_curve."""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from qmc.integrands import smooth_exact, smooth_product, smooth_variance
from qmc.integration import integrate, relative_rmse
from qmc.sequences import first_primes, halton


def one_size(N, d, runs, seed, halton_points=None):
    """Compare N-point estimators. The repeated runs measure single-run MC error."""
    exact = smooth_exact(d)

    # Restart at the same seed for each N to reproduce the original N=256 run.
    # Runs within one N are independent. Results across N share random draws.
    rng = np.random.default_rng(seed)
    mc_estimates = []
    for _ in range(runs):
        points = rng.random((N, d))
        mc_estimates.append(integrate(smooth_product, points))

    if halton_points is None:
        halton_points = np.asarray(halton(N, first_primes(d)))
    if halton_points.shape != (N, d):
        raise ValueError("Expected N Halton points in d dimensions.")
    halton_estimate = integrate(smooth_product, halton_points)

    mc_error = relative_rmse(mc_estimates, exact)
    halton_error = relative_rmse(halton_estimate, exact)
    mc_theory = np.sqrt(smooth_variance(d) / N) / abs(exact)
    return mc_error, halton_error, mc_theory


def measure(d, sizes, runs, seed):
    """Reuse the first N points of a single Halton sequence for each size."""
    points = np.asarray(halton(max(sizes), first_primes(d)))
    return [(N, *one_size(N, d, runs, seed, points[:N])) for N in sizes]


def run(output_dir="results", seed=20261129):
    """Run the standalone two-dimensional comparison."""
    rows = measure(2, [2**k for k in range(5, 16)], 30, seed)
    return save_curve(output_dir, rows, 30)


def save_curve(output_dir, rows, runs):
    """Save the 2D data and plot, also used by the full dimension study."""
    sizes = [row[0] for row in rows]
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    table = output_dir / "smooth_2d.csv"
    figure = output_dir / "smooth_2d.pdf"
    with table.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["N", "mc_relative_rmse", "halton_relative_rmse", "mc_theory"])
        writer.writerows(rows)

    # On a log-log plot, a power law C*N**p is a line of slope p.
    n, mc, qmc, theory = np.asarray(rows).T
    for name, errors in [("MC", mc), ("Halton", qmc), ("MC theory", theory)]:
        slope, _ = np.polyfit(np.log(n), np.log(errors), 1)
        print(f"{name} log-log slope: {slope:.4f}")

    fig, ax = plt.subplots(figsize=(8.1, 4.8), layout="constrained")
    ax.set_xscale("log", base=2)
    ax.set_yscale("log")
    ax.plot(n, mc, "o-", color="#336AA3", label=f"MC ({runs} runs)", lw=2, ms=5)
    ax.plot(n, qmc, "s-", color="#087E62", label="Halton", lw=2, ms=5)
    ax.plot(n, theory, "--", color="#B34A1D", label=r"MC theory ($N^{-1/2}$)", lw=1.8)
    ax.set_xticks(sizes, [f"{s:,}" for s in sizes], fontsize=9)
    ax.set_xlabel("Points per estimate, $N$")
    ax.set_ylabel("Relative RMSE")
    ax.set_title(r"Smooth integral in two dimensions   $f(x,y)=(1+x)(1+y)$",
                 loc="left", pad=12, fontsize=13)
    ax.grid(which="major", color="#DFE5E9", lw=0.7)
    ax.spines[["right", "top"]].set_visible(False)
    ax.legend(loc="lower left", frameon=False)
    fig.savefig(figure, metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)
    return figure, table


if __name__ == "__main__":
    for path in run():
        print("Saved", path.resolve())
