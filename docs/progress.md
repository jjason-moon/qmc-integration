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

## Next work session

1. Walk through the package structure and run the current checks locally.
2. Explain the conversion from point rows to function values and their average.
3. Implement the first MC convergence experiment and verify its analytic RMSE.
4. Add deterministic Halton to the same experiment with clear error labels.
