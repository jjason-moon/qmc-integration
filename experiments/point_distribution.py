"""Generate the first 2D MC-versus-Halton point distribution figure."""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from qmc import first_primes, halton


def run(output_dir, n_points=256, seed=20261129):
    """Write a vector PDF and its exact coordinates; return both output paths."""
    if n_points < 1:
        raise ValueError("n_points must be positive")

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    rng = np.random.default_rng(seed)
    mc_points = rng.random((n_points, 2))
    halton_points = np.asarray(halton(n_points, first_primes(2)))

    figure_path = output_dir / "fig01_point_distribution.pdf"
    table_path = output_dir / "fig01_points.csv"

    with table_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["method", "point_index", "x1", "x2"])
        for method, points in [("MC", mc_points), ("Halton", halton_points)]:
            for n, point in enumerate(points):
                writer.writerow([method, n, *point])

    with plt.rc_context({"pdf.fonttype": 42, "font.size": 10}):
        fig, axes = plt.subplots(1, 2, figsize=(8, 4), layout="constrained")
        for ax, points, title, color in [
            (axes[0], mc_points, "Monte Carlo", "#4477AA"),
            (axes[1], halton_points, "Halton (bases 2 and 3)", "#228833"),
        ]:
            ax.scatter(points[:, 0], points[:, 1], s=10, color=color, linewidths=0)
            ax.set(xlim=(0, 1), ylim=(0, 1), xlabel="$x_1$", ylabel="$x_2$", title=title)
            ax.set_aspect("equal")
            ax.set_xticks([0, 0.25, 0.5, 0.75, 1])
            ax.set_yticks([0, 0.25, 0.5, 0.75, 1])
            ax.grid(alpha=0.15)
        fig.suptitle(f"2D point distributions: N = {n_points}")
        fig.savefig(figure_path, metadata={"CreationDate": None, "ModDate": None})
        plt.close(fig)

    return figure_path, table_path

