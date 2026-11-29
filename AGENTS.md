# Project context

This is Junjun Sun's Scientific Computing final project on Monte Carlo,
Halton quasi-Monte Carlo, and random-shift Halton integration.

- Develop the project incrementally so the student can explain the numerical
  methods, code, and results. Keep the core methods transparent.
- Implement radical inverse, Halton sampling, random shifts, and integration
  estimators in this project. SciPy samplers are correctness references only.
- Use point indices starting at zero. Match `scipy.stats.qmc.Halton` with
  `scramble=False` for generator validation.
- Keep the original teaching script in `examples/halton_step1.py` unchanged.
- Separate deterministic absolute errors, empirical RMSE, and estimated standard
  errors. For random-shift QMC, estimate uncertainty across independent shifts.
- Compare MC and RQMC at equal total function-evaluation cost when averaging
  replicate estimates. Do not average MC benchmark replicates accidentally.
- Fix random seeds and export report figures as vector PDFs.
- Keep `RUNME.py` capable of regenerating every implemented report artifact.
- Keep `README.md`, `docs/plan.md`, and `docs/progress.md` accurate about completed
  and planned work. Do not describe unrun experiments as results.
- Run `python -m unittest discover -s tests -v` and `python RUNME.py` after
  relevant numerical or workflow changes.
- Use small commits. Do not rewrite Git history or change repository visibility
  without a user request.

