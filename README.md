# Monte Carlo versus Halton Quasi-Monte Carlo Integration

Junjun Sun · Scientific Computing, MATH-GA 2043

How much does the placement of sample points matter for numerical integration?
This project compares independent uniform points, deterministic Halton points
and randomly shifted Halton points on the unit cube. The experiments vary the
sample size, dimension and integrand. Both test integrals have exact answers.

## Reproduce the experiments

The full workflow was tested on Linux with Python 3.12.16, NumPy 2.3.5,
SciPy 1.17.0 and Matplotlib 3.10.8. Use Python 3.12 for the closest match.
All input data are generated locally. The code needs no external data files.

From a terminal on macOS or Linux, clone the repository into a new directory.
If you already have the current main branch checked out, start at the virtual
environment step in the repository root.

```bash
git clone https://github.com/jjason-moon/qmc-integration.git qmc-integration-check
cd qmc-integration-check
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python RUNME.py
```

The last command writes **7 vector PDFs and 10 CSVs** to [results/](results/README.md)
and prints their names. A full run took about 10 seconds on the test machine.
No plot windows open. A rerun replaces files with the same names and leaves
unrelated files alone. Generated outputs are ignored by Git.

The default seed is `20261129`. To write an independent copy, use
`python RUNME.py --output-dir results/check`. The optional `--n-points` flag
sets the size of the opening scatter plot only. The `--seed` flag changes
the random inputs throughout the experiments. Use the defaults for the
reported results.

## Reading the figures

| Question | PDF in results/ | Quantity |
| --- | --- | --- |
| How do the point sets fill the square? | `fig01_point_distribution.pdf` | 256 points per method |
| How fast does the error fall in 2D? | `smooth_2d.pdf` | Relative error against sample size |
| What changes with dimension? | `smooth_dimensions_loglog.pdf` | Same axes and fit range for 2, 5, 10 and 20 dimensions |
| What can go wrong with large prime bases? | `halton_projections.pdf` | Two projections of the first 32 points |
| How does a kink affect the observed errors? | `nonsmooth_convergence.pdf` | Two functions evaluated on identical inputs |
| What varies across independent shifts? | `rqmc_replicates.pdf` | 30 estimates per method at 256 points each |
| How precise is the final average? | `rqmc_comparison.pdf` | Estimated standard error at equal cost in 2D and 10D |

**Convergence figures.** Each estimate uses N points. The MC curve reports the
root mean square of the 30 individual errors divided by the absolute exact
integral. For deterministic Halton the same metric reduces to absolute
relative error. The MC theory curve uses the analytic variance. All slopes
use the eleven powers of two from 32 through 32,768. The two additional
20D sizes appear in a separate table.

**Randomized comparison.** Each method gets 30N function evaluations. Here
the 30 estimates are averaged. The standard error is their sample standard
deviation divided by the square root of 30. For MC, the mean equals the mean
of all 30N independent values. For shifted Halton, each group shares one
random shift vector, and the 30 shifts are independent. The figure uses
absolute standard errors in the units of the integral.

## Code and checks

- [qmc/](qmc/) contains the radical inverse, prime bases, Halton sequence,
  integrands, integration rule, random shifts and error calculations.
- [experiments/](experiments/) contains the individual studies. Run
  `python -m experiments.smooth_convergence` to reproduce the N = 256 row
  of `smooth_2d.csv` step by step. Run `python -m experiments.randomized_qmc --demo`
  for the shifted version at the same group size. To redraw the dimension
  plot from its CSV, run `python -m experiments.plot_dimensions`.
- [tests/](tests/) checks the implementation against hand calculations and
  SciPy's unscrambled Halton sequence. The experiments use the project's
  own generator and include index zero.
- [Experiment design](docs/plan.md), [observations](docs/progress.md) and
  [output index](results/README.md) document the numerical choices and results.
