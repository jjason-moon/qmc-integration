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
- Initial Git snapshot: `3def7ff`.
- GitHub account access is confirmed; connecting the new repository requires
  its creation and URL because the current connection cannot create a repository.

## Next work session

1. Walk through the package structure and run the current checks locally.
2. Explain the conversion from point rows to function values and their average.
3. Implement the first MC convergence experiment and verify its analytic RMSE.
4. Add deterministic Halton to the same experiment with clear error labels.
