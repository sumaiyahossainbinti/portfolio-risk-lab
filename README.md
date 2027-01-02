# Portfolio Risk Lab

**A reproducible R learning project on portfolio diversification and risk.**

## Research question

How do different asset allocations change the return distribution, volatility, risk-adjusted performance and drawdown of a portfolio under a controlled simulation?

## Method

The analysis simulates 1,260 daily observations (five years of 252 trading observations) with a fixed random seed and correlated normal innovations.

| Hypothetical asset | Annual arithmetic mean input | Annual volatility input |
| --- | ---: | ---: |
| Equity A | 8% | 20% |
| Equity B | 6% | 16% |
| Defensive | 3% | 7% |

These are illustrative assumptions, not forecasts or estimates from historical securities. The assumed pairwise correlations are 0.65 (A/B), 0.15 (A/Defensive) and 0.20 (B/Defensive).

| Portfolio | Equity A | Equity B | Defensive |
| --- | ---: | ---: | ---: |
| Concentrated equity | 100% | 0% | 0% |
| Equal weight | 33.33% | 33.33% | 33.33% |
| Balanced | 35% | 35% | 30% |

Daily portfolio returns are the weighted sum of daily asset returns. Target weights are restored at every observation, without rebalancing costs.

## Performance measures

- **Annualized geometric return:** compound growth scaled to 252 observations.
- **Annualized volatility:** daily standard deviation multiplied by the square root of 252.
- **Sharpe ratio:** annualized arithmetic excess return divided by annualized volatility; the risk-free rate is assumed to be zero.
- **Maximum drawdown:** most negative wealth-to-running-peak return, including initial wealth of one.
- **Ending wealth:** cumulative growth of one unit of capital.

## Reproduce the analysis

Install R, then run the script in the repository root. No packages, paid data or API keys are required.

```bash
Rscript analysis.R
```

The script contains basic sanity checks for wealth compounding, drawdowns, portfolio weights and the concentrated portfolio.

Expected generated outputs:

- `output/portfolio_metrics.csv` — portfolio risk and performance comparison.
- `output/portfolio_charts.pdf` — cumulative wealth and peak-to-trough drawdown charts.

## Research journal and independent cross-check

Follow the project's [research journal](RESEARCH_LOG.md) for the analytical benchmarks and repeated-sample validation.

On 31 December 2026, an independent Python implementation of the same hypothetical model passed checks across 2,000 five-year paths. To reproduce the numerical cross-check, install NumPy and run:

```bash
python validate_simulation.py
```

The script writes [validation_results.csv](validation_results.csv). It was tested using Python 3.12.16 and NumPy 2.3.5. See Chapter 1.2 in the journal for results, sampling uncertainty and limitations.

## Limitations and next steps

This is an AI-assisted educational simulation, not an empirical investment backtest. The model assumes constant means, volatilities and correlations, normally distributed returns, daily rebalancing, and zero transaction costs and taxes. A single sample path is not evidence of reliable outperformance. The next step is sensitivity analysis across random seeds, covariance assumptions and realistic rebalancing costs, followed by an extension using data with appropriate redistribution rights.

**Verification status (2 January 2027):** [GitHub Actions run 1](https://github.com/sumaiyahossainbinti/portfolio-risk-lab/actions/runs/53304486796) completed successfully for commit `43a2db2904dbb025ff84988b15a90cd580d0bff1`. The workflow executes the R script and checks output existence, finite metrics, positive volatility and wealth, and nonpositive drawdown. Numerical comparison of the generated R metrics with theoretical moments remains pending. The Python model is a separate check; its historical results have not been rerun in this audit.
