# Portfolio Risk Lab
# Base R only; no API keys or external data needed.
# Run from repository root: Rscript analysis.R

set.seed(42)
n <- 252 * 5
days_per_year <- 252
annual_mean <- c(Equity_A = 0.08, Equity_B = 0.06, Defensive = 0.03)
annual_vol <- c(0.20, 0.16, 0.07)
cor_mat <- matrix(c(1, 0.65, 0.15,
                    0.65, 1, 0.20,
                    0.15, 0.20, 1), nrow = 3, byrow = TRUE)
z <- matrix(rnorm(n * 3), nrow = n) %*% chol(cor_mat)
returns <- sweep(z, 2, annual_vol / sqrt(days_per_year), "*")
returns <- sweep(returns, 2, annual_mean / days_per_year, "+")
colnames(returns) <- names(annual_mean)

# Target weights are restored daily, without transaction costs.
weights <- rbind(
  Concentrated_equity = c(1, 0, 0),
  Equal_weight = c(1/3, 1/3, 1/3),
  Balanced = c(0.35, 0.35, 0.30)
)
stopifnot(all(abs(rowSums(weights) - 1) < 1e-10))
stopifnot(all(returns > -1))
portfolios <- returns %*% t(weights)

wealth_index <- function(r) cumprod(1 + r)
drawdown <- function(r) {
  wealth <- wealth_index(r)
  wealth / cummax(c(1, wealth))[-1] - 1
}
metrics <- function(r, periods = 252, rf = 0) {
  wealth <- wealth_index(r)
  vol <- sd(r) * sqrt(periods)
  c(
    annualized_geometric_return = tail(wealth, 1)^(periods / length(r)) - 1,
    annualized_volatility = vol,
    sharpe_ratio = if (vol > 0) (mean(r) * periods - rf) / vol else NA_real_,
    max_drawdown = min(drawdown(r)),
    ending_wealth = tail(wealth, 1)
  )
}

# Simple sanity checks for compounding and drawdown calculations.
stopifnot(isTRUE(all.equal(wealth_index(c(0.10, -0.10)), c(1.1, 0.99))))
stopifnot(isTRUE(all.equal(drawdown(c(0.10, -0.10)), c(0, -0.10))))
stopifnot(isTRUE(all.equal(drawdown(c(-0.10, 0.20)), c(-0.10, 0))))
stopifnot(isTRUE(all.equal(as.numeric(portfolios[, "Concentrated_equity"]),
                           as.numeric(returns[, "Equity_A"]))))

results <- as.data.frame(t(apply(portfolios, 2, metrics)))
results$portfolio <- rownames(results)
results <- results[, c("portfolio", setdiff(names(results), "portfolio"))]
rownames(results) <- NULL
print(results, row.names = FALSE, digits = 4)

dir.create("output", showWarnings = FALSE)
write.csv(results, "output/portfolio_metrics.csv", row.names = FALSE)
wealth <- apply(portfolios, 2, wealth_index)
drawdowns <- apply(portfolios, 2, drawdown)
colors <- c("#B65F43", "#306B8C", "#39836D")

pdf("output/portfolio_charts.pdf", width = 9, height = 6)
matplot(0:n, rbind(1, wealth), type = "l", lty = 1, lwd = 2,
        col = colors, xlab = "Trading observation", ylab = "Wealth per unit",
        main = "Simulated portfolio growth")
legend("topleft", legend = colnames(portfolios), col = colors,
       lty = 1, lwd = 2, bty = "n")
matplot(0:n, rbind(0, drawdowns) * 100, type = "l", lty = 1, lwd = 2,
        col = colors, xlab = "Trading observation", ylab = "Drawdown (%)",
        main = "Peak-to-trough drawdown")
legend("bottomleft", legend = colnames(portfolios), col = colors,
       lty = 1, lwd = 2, bty = "n")
dev.off()
cat("Generated output/portfolio_metrics.csv and output/portfolio_charts.pdf\n")
