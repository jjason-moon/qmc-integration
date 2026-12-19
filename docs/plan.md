# Scope and experiment plan

## Fixed scope

- Methods: ordinary MC; deterministic Halton QMC; random-shift Halton QMC.
- Core generators and estimators are implemented in this project.
- SciPy's unscrambled Halton is a validation reference, not the core sampler.
- Do not presuppose that Halton wins or that a nonsmooth function must be worse.
- Halton uses indices starting at zero throughout.

## Experiments

| Stage | Configuration | Output and measurement |
| --- | --- | --- |
| 1: point generation | 2D, N=256, seed=20261129 | MC/Halton scatter plot, coordinate CSV |
| 2: smooth integral | f_d(x)=product_j(1+x_j), d=2,5,10,20; N=2^5,...,2^15 | Log-log relative error curves; exact integral (3/2)^d |
| 3: nonsmooth example | g(x,y)=abs(x+y-1), d=2; same N range | Relative error curves; exact integral 1/3 |
| 4: randomized extension | Smooth f_d at d=2,10; R=30 independent shifts | SE of the replicate mean, compared with MC at equal total cost RN |

All four stages run from RUNME.py. The dimension study also examines the first
32 points projected onto coordinates (1, 2) and (19, 20). The 20D follow-up
uses N = 65,536 and 131,072. These sizes are excluded from the fitted slopes.
For the kink example, compare signed half-sample errors and the nearby
prefixes N = 254 through 258 to investigate the dip at N = 256.

## Quantities and replication

In deterministic-QMC comparisons, report Halton's absolute relative error
`abs(estimate-I)/I`. For MC use 30 independent N-point estimates to compute
`sqrt(mean((estimate_r-I)**2))/I`. Those repetitions evaluate the N-point MC
estimator; they are not averaged into a different estimator for this plot.

In the random-shift extension, every replicate uses one shared uniform shift
vector for its entire N-point Halton set. Shifts are independent across
replicates. The final estimate is the mean of R replicate estimates J_r, with
estimated SE `std(J, ddof=1)/sqrt(R)`. MC uses the same total RN function
evaluations, and can be organized into R independent N-point groups as well.

The default seed is 20261129. The MC generator restarts for each (d, N),
so different rows can share draws. Within a row, independent MC groups use
successive draws from the same stream. The 2D integrands use identical
points. Random shifts use a separate generator initialized with [seed, d, N].
Halton point sets are nested prefixes. Fits summarize the tested grid.

## Analytic MC checks from the theory lesson

- Smooth function relative RMSE: `sqrt(((28/27)^d-1)/N)`.
- Nonsmooth function relative RMSE: `1/sqrt(2*N)`.
- These are theoretical RMSE values, distinct from their empirical estimates.

## Theory and report work

- MC unbiasedness and variance; SE versus RMSE.
- Radical inverse and Halton construction.
- Star discrepancy and the 1D error-bound derivation.
- Koksma-Hlawka inequality: state bounded HK-variation assumptions accurately.
- Fixed-d Halton discrepancy bound O((log N)^d/N), with dimension-dependent
  constants; distinguish this bound from measured finite-sample error.
- Read the relevant parts of the three references in report/references.bib.
- Complete the precise multidimensional variation definition when writing.

