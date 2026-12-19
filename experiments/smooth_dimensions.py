"""Compare dimensions using the same N values as the 2D experiment.

From the project root, run python -m experiments.smooth_dimensions
Add --extend to test two more sizes in 20D, outside the slope fits.
"""

import argparse
import csv
from pathlib import Path

import numpy as np

from experiments import plot_dimensions, smooth_curve


def write_csv(path, rows):
    """Use the same columns for the main grid and the separate 20D follow-up."""
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["d", "N", "mc_relative_rmse", "halton_relative_rmse", "mc_theory"])
        writer.writerows(rows)


def run(output_dir="results", seed=20261129, extend=False):
    """Fit both methods on the same grid and optionally extend the 20D run."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    sizes = [2**k for k in range(5, 16)]
    runs = 30
    rows, slopes, paths = [], [], []
    for d in (2, 5, 10, 20):
        follow_up = [2**16, 2**17] if extend and d == 20 else []
        data = smooth_curve.measure(d, sizes + follow_up, runs, seed)
        main = data[:len(sizes)]
        rows.extend((d, *row) for row in main)
        if d == 2:
            paths.extend(smooth_curve.save_curve(output_dir, main, runs))

        # Exclude the extra 20D points from every slope and the four-panel plot.
        n, mc, halton, theory = np.asarray(main).T
        mc_slope = np.polyfit(np.log(n), np.log(mc), 1)[0]
        halton_slope = np.polyfit(np.log(n), np.log(halton), 1)[0]
        first = next((N for N, _, h, t in data if h < t), None)
        slopes.append((d, mc_slope, halton_slope, first))
        print(f"d={d:2d}   MC slope={mc_slope:.4f}   Halton slope={halton_slope:.4f}"
              f"   first tested N below MC theory={first}")

        if follow_up:
            extra = output_dir / "smooth_20d_extra.csv"
            write_csv(extra, [(d, *row) for row in data[len(sizes):]])
            paths.append(extra)

    table = output_dir / "smooth_dimensions.csv"
    write_csv(table, rows)
    rates = output_dir / "smooth_slopes.csv"
    with rates.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["d", "mc_slope", "halton_slope", "first_tested_N_below_mc_theory"])
        writer.writerows(slopes)
    paths.extend([table, rates, plot_dimensions.run(output_dir)])
    return paths


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--extend", action="store_true", help="also run the 20D follow-up")
    args = parser.parse_args()
    for path in run(extend=args.extend):
        print("Saved", path.resolve())
