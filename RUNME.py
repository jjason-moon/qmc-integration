"""Regenerate the MC, Halton and randomized Halton figures and tables."""

import argparse
from pathlib import Path

from experiments import (
    halton_projections, nonsmooth_convergence, point_distribution,
    randomized_qmc, smooth_dimensions,
)


def main():
    """Run all studies from their inputs, including the two extra 20D sizes."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n-points", type=int, default=256,
                        help="Points per method in the opening scatter plot only")
    parser.add_argument("--seed", type=int, default=20261129)
    parser.add_argument("--output-dir", type=Path, default=Path(__file__).parent / "results")
    args = parser.parse_args()
    folder = args.output_dir
    if args.seed < 0 or args.n_points < 1:
        parser.error("Use a nonnegative seed and a positive point count.")

    print(f"1. MC and Halton points (seed {args.seed})", flush=True)
    paths = list(point_distribution.run(folder, args.n_points, args.seed))
    print("2. Smooth integral across dimensions and Halton projections", flush=True)
    paths.extend(smooth_dimensions.run(folder, args.seed, extend=True))
    paths.extend(halton_projections.run(folder))
    print("3. Smooth and kinked functions on the unit square", flush=True)
    paths.extend(nonsmooth_convergence.run(folder, args.seed))
    print("4. Independent random shifts and equal-cost MC", flush=True)
    paths.extend(randomized_qmc.run(folder, args.seed))

    for path in paths:
        if path.stat().st_size == 0:
            raise RuntimeError(f"Empty output file {path}")
    print(f"Saved {len(paths)} files in {folder.resolve()}")
    for path in paths:
        print(f"  {path.name}")


if __name__ == "__main__":
    main()
