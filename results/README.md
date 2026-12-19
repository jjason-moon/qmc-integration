# Output index

Run `python RUNME.py` from the project root. The following files are generated
locally in this directory. Each CSV has one header row in addition to the
data rows listed here.

| Table | Rows | What to look for |
| --- | ---: | --- |
| `fig01_points.csv` | 512 | The coordinates in `fig01_point_distribution.pdf` at the default point count |
| `smooth_2d.csv` | 11 | The 2D slice of the dimension study, plotted in `smooth_2d.pdf` |
| `smooth_dimensions.csv` | 44 | Four dimensions on a common grid, plotted in `smooth_dimensions_loglog.pdf` |
| `smooth_20d_extra.csv` | 2 | Follow-up sizes 65,536 and 131,072 in 20D |
| `smooth_slopes.csv` | 4 | Fitted log-log slopes on the common grid and first tested N with Halton error below MC theory, including the follow-up in that search |
| `halton_projections.csv` | 2 | Bases, counts and absolute gaps for the shaded square in `halton_projections.pdf` |
| `nonsmooth_convergence.csv` | 22 | Errors in `nonsmooth_convergence.pdf` and signed errors for each half of each point set |
| `nonsmooth_neighbors.csv` | 5 | Kink estimates at N from 254 through 258 |
| `rqmc_replicates.csv` | 660 | One pair of group estimates per row. The 2D rows with N = 256 give `rqmc_replicates.pdf` |
| `rqmc_results.csv` | 22 | Group means, standard errors, total budgets and the MC-to-RQMC SE ratio for `rqmc_comparison.pdf` |

The convergence CSVs store relative errors as fractions. Multiply by 100 for
percentages. The column `halton_relative_rmse` is the absolute relative error
of the single deterministic estimate. In the randomized tables, the standard
errors are absolute and `se_ratio` above one means a smaller estimated SE for
shifted Halton in that run.
