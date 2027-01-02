# From Market Data to Portfolio Decisions: A Nordic Finance Research Journey

## Index

1. [Portfolio risk foundations](README.md)
   - 29 December 2026: [Simulation baseline](analysis.R)
   - 30 December 2026: Chapter 1.1 — analytical benchmark (below)
   - 31 December 2026: [Chapter 1.2: simulation validation and estimation uncertainty](#chapter-12-how-much-can-five-years-of-simulated-returns-tell-us)
   - 2 January 2027: Chapter 1.3: correlation sensitivity (below)
2. Real market evidence — planned
3. Drivers of returns — planned
4. Portfolio construction and evaluation — planned
5. Investment research communication — planned

## Chapter 1.1 — What should diversification achieve before simulation?

30 December 2026

Before interpreting the [initial simulation](analysis.R), calculate its model-implied annual arithmetic mean as w' mu and variance as w' Sigma w, where covariance entries are sigma_i sigma_j rho_ij.

| Allocation | Annual arithmetic mean | Annual volatility |
|---|---:|---:|
| Concentrated equity | 8.0000% | 20.0000% |
| Equal weight | 5.6667% | 11.5845% |
| Balanced | 5.8000% | 12.0351% |

These theoretical moments were independently calculated in JavaScript from the hypothetical assumptions in the R script. The concentrated allocation recovers its input mean and volatility. The diversified allocations have lower model-implied volatility, but this does not establish superior investment performance. These are not realized market returns or CAGR.

The R simulation remains unverified at runtime; no external market observations were used in this installment.

Next question: Does the R simulation reproduce these expected moments within reasonable sampling variation? Execute and validate the baseline before extending it to real market data.

## Chapter 1.2: How much can five years of simulated returns tell us?

31 December 2026

Chapter 1.1 established theoretical expectations. The next question is whether repeated samples from the same model recover those expectations, and how uncertain a single sample can be.

The independent [Python validation](validate_simulation.py) generates 2,000 separate paths of 1,260 daily observations each, using the same hypothetical means, volatilities, correlations and allocation rules as the R baseline. Each path starts afresh. The covariance is decomposed via Cholesky, and the daily portfolio returns use constant target weights. The random seed is 42. No market observations are used.

| Allocation | Model mean | Mean across paths | Model volatility | Mean sampled volatility |
|---|---:|---:|---:|---:|
| Concentrated equity | 8.00% | 8.00% | 20.00% | 19.99% |
| Equal weight | 5.67% | 5.73% | 11.58% | 11.58% |
| Balanced | 5.80% | 5.86% | 12.04% | 12.03% |

The averages are close to the analytical benchmarks. A second question matters more for interpreting one five-year sample:

| Allocation | Standard error of estimated annual mean | Central 95% of simulated annual mean estimates | Theoretical 95% interval coverage |
|---|---:|---:|---:|
| Concentrated equity | 8.94 pp | -9.54% to 25.76% | 94.8% |
| Equal weight | 5.18 pp | -4.32% to 15.88% | 95.0% |
| Balanced | 5.38 pp | -4.73% to 16.39% | 94.9% |

Under the iid normal model, the annualized arithmetic sample mean has standard error equal to annual volatility divided by the square root of the number of years. The wide intervals show why even five years can provide a noisy estimate of expected return. They describe the distribution of sample estimates under the stipulated model, not realized market performance or future return forecasts.

**Verification:** Run with Python 3.12.16 and NumPy 2.3.5. All coded checks passed, including portfolio weights, positive-definite covariance, Cholesky reconstruction, analytical moments, mean-estimate coverage and mean sampled volatility. Two runs produced identical output locally. The full [results CSV](validation_results.csv) contains estimates in decimal units. The checks validate this independent implementation under model assumptions, not the R code itself. Rscript was unavailable in the execution environment; no claim is made that the R script ran successfully.

**Limitations:** Gaussian independent returns, fixed parameters, daily rebalancing and no transaction costs or taxes are simplifications. Neither the Monte Carlo results nor the analytical benchmarks are evidence of real-market performance.

**Next question:** Execute the original R baseline when an R runtime is available, check its outputs against the analytical moments and then investigate how correlation assumptions affect diversification.

## Chapter 1.3: When does diversification weaken?

2 January 2027

Following Chapter 1.2, isolate the two equity assets from the original model and allocate 50% to each. Hold annual volatilities at 20% and 16%; vary their correlation. Portfolio variance is 0.0164 + 0.016 rho. This is a two-asset sensitivity exercise, not the original three-asset equal-weight portfolio.

| Correlation | Annual volatility |
|---:|---:|
| -1.00 | 2.0000% |
| -0.50 | 9.1652% |
| 0.00 | 12.8062% |
| 0.50 | 15.6205% |
| 0.65 | 16.3707% |
| 1.00 | 18.0000% |

Calculated directly from the covariance formula. At correlation +1 volatility equals the weighted average (18%); at -1 it equals the absolute difference (2%). These are theoretical bounds under fixed marginal volatilities, not historical evidence. No external data were used.

A [GitHub Actions workflow](.github/workflows/r-validation.yml) has been added to run the original R script and check generated outputs. Workflow execution must be confirmed separately before claiming R validation passed.

Next question: How does the three-asset portfolio respond to feasible joint correlation changes? Verify the R workflow result first.

### Verification update (2 January 2027)

[GitHub Actions run 1](https://github.com/sumaiyahossainbinti/portfolio-risk-lab/actions/runs/53304486796) succeeded for commit `43a2db2904dbb025ff84988b15a90cd580d0bff1`. This supersedes the earlier R runtime limitation. The workflow checks basic output validity, not agreement with theoretical moments. An independent arithmetic recalculation of the three model volatilities reproduced 0.2000000000, 0.1158447237 and 0.1203511529; the two-asset result at correlation 0.65 is 0.1637070554. No new market data or Monte Carlo execution is claimed. Next: inspect R output artifacts and automate Python regression tests.
