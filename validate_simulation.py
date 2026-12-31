"""Independent Monte Carlo check of the assumptions in analysis.R.

Run with Python 3 and NumPy: python validate_simulation.py
The Python random stream is distinct from R's. This checks the model,
not the execution of the R program.
"""
import csv
from pathlib import Path
import numpy as np

PER_YEAR = 252
N = 5 * PER_YEAR
PATHS = 2000
SEED = 42
MU = np.array([0.08, 0.06, 0.03])
SD = np.array([0.20, 0.16, 0.07])
CORR = np.array([[1, 0.65, 0.15], [0.65, 1, 0.20], [0.15, 0.20, 1]])
NAMES = ("Concentrated_equity", "Equal_weight", "Balanced")
W = np.array([[1, 0, 0], [1/3, 1/3, 1/3], [0.35, 0.35, 0.30]])


def benchmark():
    cov = np.outer(SD, SD) * CORR
    return W @ MU, np.sqrt(np.einsum("ij,jk,ik->i", W, cov, W)), cov


def simulate():
    expected, vol, cov = benchmark()
    # Model validation and regression checks against Chapter 1.1.
    np.testing.assert_allclose(W.sum(axis=1), 1)
    np.testing.assert_allclose(CORR, CORR.T)
    assert np.linalg.eigvalsh(cov).min() > 0
    np.testing.assert_allclose(expected, [0.08, 0.0566666666666667, 0.058])
    np.testing.assert_allclose(vol, [0.2, 0.11584472366059664, 0.12035115288188974])
    rng = np.random.default_rng(SEED)
    lower_chol = np.linalg.cholesky(cov / PER_YEAR)
    np.testing.assert_allclose(lower_chol @ lower_chol.T, cov / PER_YEAR)
    means = np.empty((PATHS, len(NAMES)))
    vols = np.empty_like(means)
    for i in range(PATHS):
        # Identical weight convention to R: daily constant weights, no costs.
        asset_returns = rng.standard_normal((N, 3)) @ lower_chol.T + MU / PER_YEAR
        assert np.all(asset_returns > -1)
        portfolio_returns = asset_returns @ W.T
        np.testing.assert_allclose(portfolio_returns[:, 0], asset_returns[:, 0])
        means[i] = portfolio_returns.mean(axis=0) * PER_YEAR
        vols[i] = portfolio_returns.std(axis=0, ddof=1) * np.sqrt(PER_YEAR)

    # For Gaussian iid returns, the annualized sample arithmetic mean has
    # exact standard error sigma * sqrt(252 / N). Normal 95% intervals below
    # describe repeated estimates around the model mean, not asset return forecasts.
    se = vol * np.sqrt(PER_YEAR / N)
    covered = np.abs(means - expected) <= 1.959963984540054 * se
    coverage = covered.mean(axis=0)
    # Broad pre-specified diagnostic bounds; not proof of model realism.
    assert np.all(np.abs(means.mean(axis=0) - expected) < 4 * se / np.sqrt(PATHS))
    assert np.all((coverage > 0.92) & (coverage < 0.98))
    assert np.all(np.abs(vols.mean(axis=0) / vol - 1) < 0.01)
    rows = []
    for j, name in enumerate(NAMES):
        low, high = np.quantile(means[:, j], [0.025, 0.975])
        v_low, v_high = np.quantile(vols[:, j], [0.025, 0.975])
        rows.append(dict(
            portfolio=name, model_mean=expected[j], model_volatility=vol[j],
            sample_mean_average=means[:, j].mean(), sample_volatility_average=vols[:, j].mean(),
            mean_standard_error=se[j], mean_p025=low, mean_p975=high,
            vol_p025=v_low, vol_p975=v_high, mean_95pct_coverage=coverage[j]
        ))
    return rows


if __name__ == "__main__":
    rows = simulate()
    output = Path(__file__).resolve().parent / "validation_results.csv"
    with output.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        for row in rows:
            writer.writerow({k: f"{v:.8f}" if isinstance(v, np.floating) else v
                             for k, v in row.items()})
    print(f"PASS: {PATHS} independent paths of {N} observations; all model checks passed.")
    print(f"NumPy {np.__version__}; output: {output.name}")
