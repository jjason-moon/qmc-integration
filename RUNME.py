"""Regenerate all currently implemented figures and numeric output.

Run from the repository root with `python RUNME.py`.
Additional experiments will be connected here as they are implemented.
"""

import argparse
from pathlib import Path

from experiments.point_distribution import run


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n-points", type=int, default=256)
    parser.add_argument("--seed", type=int, default=20261129)
    parser.add_argument("--output-dir", type=Path, default=Path(__file__).parent / "results")
    args = parser.parse_args()

    print("Stage 1: MC and Halton point distributions")
    print(f"N={args.n_points}, seed={args.seed}")
    for path in run(args.output_dir, args.n_points, args.seed):
        print(f"Saved: {path.resolve()}")


if __name__ == "__main__":
    main()

