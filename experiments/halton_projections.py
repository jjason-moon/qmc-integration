"""Show how two projections of the first 32 points fill the unit square.

Run python -m experiments.halton_projections from the project root.
"""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np

from qmc.sequences import first_primes, halton


def run(output_dir="results"):
    """Count points in one anchored box for each coordinate pair."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    pdf = output_dir / "halton_projections.pdf"
    bases = first_primes(20)
    points = np.asarray(halton(32, bases))

    fig, axes = plt.subplots(1, 2, figsize=(9.0, 5.1))
    fig.subplots_adjust(left=.085, right=.98, bottom=.205, top=.815, wspace=.23)
    fig.suptitle("Two projections of the same 32 Halton points", y=.988,
                 fontsize=16, color="#152D43", fontweight="semibold")
    fig.text(.5, .893, "The shaded square covers 25% of the area, equivalent to 8 of 32 points.",
             fontsize=10.7, color="#425A70", ha="center")

    counts = []
    for ax, (i, j) in zip(axes, [(0, 1), (18, 19)]):
        x, y = points[:, i], points[:, j]
        inside = (x < .5) & (y < .5)
        count = int(inside.sum())
        gap = abs(inside.mean() - .25)
        counts.append((i+1, j+1, bases[i], bases[j], len(points), count, gap))
        ax.add_patch(Rectangle((0, 0), .5, .5, facecolor="#DBF3EB", edgecolor="none"))
        ax.plot([0, .5, .5], [.5, .5, 0], "--", color="#078566", lw=1.25)
        ax.scatter(x, y, s=24, color=np.where(inside, "#007457", "#2B62A4"),
                   edgecolors="white", linewidths=.65, clip_on=False, zorder=4)
        ax.set_aspect("equal")
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ticks = [0, .25, .5, .75, 1]
        labels = ["0", "0.25", "0.5", "0.75", "1"]
        ax.set_xticks(ticks, labels)
        ax.set_yticks(ticks, labels)
        ax.tick_params(length=0, pad=5, labelsize=9, colors="#344A61")
        ax.set_xlabel(f"$x_{{{i+1}}}$", fontsize=12, labelpad=2)
        ax.set_ylabel(f"$x_{{{j+1}}}$", fontsize=12, rotation=0, labelpad=12)
        ax.set_axisbelow(True)
        ax.grid(color="#D8E3EA", linewidth=.68)
        for spine in ax.spines.values():
            spine.set_color("#9BAFBD")
        ax.set_title(f"Bases {bases[i]} and {bases[j]}", fontsize=12, loc="left",
                     color="#152D43", fontweight="semibold", pad=8)
        ax.text(.5, -.245, f"{count} of 32 inside   ·   {100*inside.mean():g}%",
                ha="center", transform=ax.transAxes, color="#00694F",
                fontsize=11, fontweight="semibold")
        print(f"Coordinates {i+1}, {j+1}   count {count}/32   box discrepancy {gap:.5f}")

    with plt.rc_context({"pdf.fonttype": 42}):
        fig.savefig(pdf, metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)
    table = output_dir / "halton_projections.csv"
    with table.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["coord_i", "coord_j", "base_i", "base_j", "N", "inside", "box_gap"])
        writer.writerows(counts)
    return pdf, table


if __name__ == "__main__":
    for path in run():
        print("Saved", path.resolve())
