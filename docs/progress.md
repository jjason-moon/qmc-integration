# Progress log

## 2026-11-29 - Structured project setup

- Preserved the original lesson script under examples/halton_step1.py.
- Moved the numerical core into qmc/sequences.py, retaining halton(N, bases).
- Added prime-base generation, parameter validation, and reference checks.
- Added a single RUNME.py entry point and the first point-distribution experiment.
- Added pinned dependencies, a project plan, report references, and Git ignores.
- Validation: all four unittest cases passed, including SciPy comparisons in
  dimensions 2, 5, 10, and 20 with 257 points per comparison.
- RUNME.py generated the vector PDF and the 512-row coordinate table using
  N=256 points per method and seed 20261129. The figure was visually checked.
- The original teaching example remains byte-for-byte unchanged.
- Fresh-clone verification passed with the installed pinned dependencies; the
  regenerated PDF and CSV were byte-for-byte identical, and Git remained clean.
- Public repository: https://github.com/jjason-moon/qmc-integration.
- The initialization and validation snapshots are recorded in order on GitHub
  as `3f16ad1` and `b0ea6de`. Original local setup commits are retained on the
  `setup-local-history` branch; ongoing development uses the remote-backed `main`.

## 2026-12-19 - Full numerical study

All experiments below use the default seed 20261129. The convergence plots
measure the error of an N-point estimate. The randomized comparison measures
the standard error of a mean based on 30N evaluations.

| Dimension | MC slope | Halton slope | First tested N with Halton error below theoretical MC RMSE |
| ---: | ---: | ---: | ---: |
| 2 | -0.4941 | -0.9197 | 32 |
| 5 | -0.4998 | -0.8814 | 256 |
| 10 | -0.4796 | -0.8140 | 4,096 |
| 20 | -0.4878 | -0.6200 | 131,072 |

The slope fits use N = 32 through 32,768 on the same power-of-two grid.
Only the last column includes the two extra 20D measurements. These are
observations on a finite grid. Neither the slope nor the first crossing
establishes an asymptotic rate or a permanent advantage.

- With 32 Halton points, 9 fall in the lower-left quarter for coordinates
  (1, 2) and all 32 for coordinates (19, 20). The latter box gives a
  discrepancy lower bound of 0.75. This is one box, so the full supremum
  can be larger.
- For the kink at N = 256, the signed relative errors of the two halves
  were +0.31437% and -0.33250%. Their average was about -0.00907%.
  At N = 257 it rose to +0.20326%. Cancellation explains this local dip.
- At d = 2 and N = 256, each method used 7,680 evaluations. The estimated
  SE was 0.005718 for MC and 0.000815 for shifted Halton. Across the 22
  tested cases, shifted Halton had a smaller estimated SE in 21. The
  exception was d = 10, N = 64. The comparisons share some MC draws.

## Reproduction checks

- All 12 tests passed. A clean local clone with the specified dependencies
  regenerated 7 vector figures and 10 tables. Every output matched the
  original full run byte for byte in the same environment.
- The seven original data tables matched the standalone experiments.
  The extra tables record slopes, projection counts and nearby kink errors.
- The randomized summary was independently recomputed from all 660 pairs
  of replicate estimates. The cost, means and SEs agreed in every row.

## Reconciling the standalone scripts

The original experiments are preserved on `backup/local-experiments`. Running
those scripts and the combined workflow with the same dependencies produced
seven identical CSVs and seven identical PDFs. The combined workflow uses
the corrected log-log dimension figure. The earlier linear-axis version
is omitted. The standalone N = 256 example remains available through
`python -m experiments.smooth_convergence`.

## Remaining work

Choose figures for the presentation and report, explain the error measures
in the captions, and check the repository link against the final report.
