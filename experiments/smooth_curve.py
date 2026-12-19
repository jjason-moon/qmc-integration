import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from qmc.integrands import smooth_exact, smooth_product, smooth_variance
from qmc.integration import integrate, relative_rmse
from qmc.sequences import first_primes, halton

def one_size(N, d, R, seed):

    exact = smooth_exact(d)

    # Monte Carlo
    rng = np.random.default_rng(seed)
    mc_estimates = []

    for _ in range(R):
        points = rng.random((N, d))
        mc_estimates.append(integrate(smooth_product, points))

    # Halton QMC
    halton_points = np.asarray(halton(N, first_primes(d)))
    halton_estimate = integrate(smooth_product, halton_points)

    # Relative RMSE
    mc_error = relative_rmse(mc_estimates, exact)
    halton_error = relative_rmse(halton_estimate, exact)

    # Theoretical MC relative RMSE
    mc_theory = np.sqrt(smooth_variance(d) / N) / abs(exact)

    return mc_error, halton_error, mc_theory

def run(output_dir="results", seed=20261129):

    d = 2
    R = 30

    sizes = [2**k for k in range(5, 16)]

    rows = []

    for N in sizes:

        mc, qmc, theory = one_size(N, d, R, seed)

        rows.append((N, mc, qmc, theory))

        print(
            f"N={N:5d}  MC={mc:.5%}  "
            f"Halton={qmc:.5%}  Theory={theory:.5%}"
        )

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    table = output_dir / "smooth_2d.csv"

    with table.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)

        writer.writerow([
            "N",
            "mc_relative_rmse",
            "halton_relative_rmse",
            "mc_theory"
        ])

        writer.writerows(rows)

        # Extract experiment data
    n, mc, qmc, theory = np.asarray(rows).T

    # Estimate convergence rates
    for name, errors in [
        ("MC", mc),
        ("Halton", qmc),
        ("MC theory", theory)
    ]:

        slope, intercept = np.polyfit(
            np.log(n),
            np.log(errors),
            1
        )###1 implies linear regression###

        print(f"{name} log-log slope: {slope:.4f}")

        # Create figure
    fig, ax = plt.subplots(
        figsize=(8.1, 4.8),
        layout="constrained"
    )

    # Logarithmic scales
    ax.set_xscale("log", base=2)
    ax.set_yscale("log")

    # MC empirical error
    ax.plot(
        n, mc, "o-",
        color="#336AA3",
        label=f"MC ({R} runs)",
        lw=2, ms=5
    )

    # Halton error
    ax.plot(
        n, qmc, "s-",
        color="#087E62",
        label="Halton",
        lw=2, ms=5
    )

    # MC theoretical error
    ax.plot(
        n, theory, "--",
        color="#B34A1D",
        label=r"MC theory ($N^{-1/2}$)",
        lw=1.8
    )
        # Labels and formatting
    ax.set_xticks(
        sizes,
        [f"{s:,}" for s in sizes],
        fontsize=9
    )

    ax.set_xlabel("Points per estimate, $N$")
    ax.set_ylabel("Relative RMSE")

    ax.set_title(
        r"Smooth integral in two dimensions   $f(x,y)=(1+x)(1+y)$",
        loc="left",
        pad=12,
        fontsize=13
    )

    ax.grid(which="major", color="#DFE5E9", lw=0.7)

    ax.spines[["right", "top"]].set_visible(False)

    ax.legend(loc="lower left", frameon=False)

    # Save vector PDF
    figure = output_dir / "smooth_2d.pdf"

    fig.savefig(
        figure,
        metadata={"CreationDate": None, "ModDate": None}
    )

    plt.close(fig)

    print("Saved:", figure.resolve())

    return figure, table
if __name__ == "__main__":
    run()