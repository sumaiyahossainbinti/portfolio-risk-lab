# From Market Data to Portfolio Decisions: A Nordic Finance Research Journey

## Index

1. [Portfolio risk foundations](README.md)
   - 29 December 2026: [Simulation baseline](analysis.R)
   - 30 December 2026: Chapter 1.1 — analytical benchmark (below)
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
