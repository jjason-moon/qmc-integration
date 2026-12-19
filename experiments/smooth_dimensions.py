"""Compare dimensions using the same N values as the 2D experiment.

From the project root, run python -m experiments.smooth_dimensions
Add --extend to test two more sizes in 20D, outside the slope fits.
"""

import argparse
import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from experiments.smooth_curve import one_size


def write_csv(path, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["d", "N", "mc_relative_rmse", "halton_relative_rmse", "mc_theory"])
        writer.writerows(rows)


def run(output_dir="results", seed=20261129, extend=False):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    dimensions = [2, 5, 10, 20]
    sizes = [2**k for k in range(5, 16)]
    R = 30
    rows = []

    fig, axes = plt.subplots(2, 2, figsize=(9, 6.8), sharex=True, sharey=True)
    for d, ax in zip(dimensions, axes.flat):
        # one_size returns MC, Halton and exact MC relative RMSE, in that order.
        errors = []
        for N in sizes:
            mc, halton, theory = one_size(N, d, R, seed)
            errors.append((mc, halton, theory))
            rows.append((d, N, mc, halton, theory))

        # Fit separate lines on the same log-log grid for every dimension.
        mc, halton, theory = np.asarray(errors).T
        mc_slope = np.polyfit(np.log(sizes), np.log(mc), 1)[0]
        halton_slope = np.polyfit(np.log(sizes), np.log(halton), 1)[0]
        print(f"d={d:2d}   MC slope={mc_slope:.4f}   Halton slope={halton_slope:.4f}")
        # The theoretical benchmark is independent of the random seed.
        first = next((n for n, h, t in zip(sizes, halton, theory) if h < t), None)
        ax.plot(sizes, mc, "o-", color="#336AA3", label=f"MC ({R} runs)", lw=1.9, ms=4.5)
        ax.plot(sizes, halton, "s-", color="#087E62", label="Halton", lw=1.9, ms=4.5)
        ax.plot(sizes, theory, "--", color="#B34A1D", label="MC theory", lw=1.6)
        ax.set_title(f"$d = {d}$", loc="left", fontsize=13, pad=7)
        ax.set_title(f"Halton slope  {halton_slope:.3f}", loc="right",
                     color="#086B54", fontsize=10, pad=7)
        ax.set_xticks(sizes[::2], [f"{v:,}" for v in sizes[::2]])
        ax.tick_params(labelsize=9, which="major", length=3, pad=4)
        ax.tick_params(which="minor", length=0)
        ax.grid(which="major", color="#DBE3EA", lw=0.7)
        ax.spines[["top", "right"]].set_visible(False)
        ax.spines[["bottom", "left"]].set_color("#92A3B4")

    fig.subplots_adjust(left=.105, right=.97, bottom=.12, top=.84, wspace=.10, hspace=.29)
    fig.suptitle("MC and Halton integration as dimension increases", fontsize=15, y=.985)
    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", bbox_to_anchor=(.5, .945),
               ncol=3, frameon=False, fontsize=10.5)
    fig.supxlabel("Points per estimate, $N$", y=.026, fontsize=11)
    fig.supylabel("Relative RMSE", x=.012, fontsize=11)
    figure = output_dir / "smooth_dimensions.pdf"
    table = output_dir / "smooth_dimensions.csv"
    fig.savefig(figure, metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)
    write_csv(table, rows)
    paths = [figure, table]

    # Follow-up only. These two points never enter the common plot or fits.
    if extend:
        extra = []
        for N in [2**16, 2**17]:
            mc, halton, theory = one_size(N, 20, R, seed)
            extra.append((20, N, mc, halton, theory))
            print(f"d=20   N={N:,}   MC={mc:.4%}   Halton={halton:.4%}   theory={theory:.4%}")
        extra_path = output_dir / "smooth_20d_extra.csv"
        write_csv(extra_path, extra)
        paths.append(extra_path)
    return paths


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--extend", action="store_true", help="also run the 20D follow-up")
    args = parser.parse_args()
    for path in run(extend=args.extend):
        print("Saved", path.resolve())
