# OPTIM, Algorithmes de l'optimisation non linéaire, chapitre 1 : conditions du premier et du second ordre. Données fictives.

f <- function(x, y) x + 2 * y + 32 / (x * y)
# pentes au reglage (2, 4), par petites differences
cat("pentes exactes :", 1 - 32 / (2^2 * 4), 2 - 32 / (2 * 4^2), "\n")
for (h in 10^-c(1, 3, 6, 9, 12, 15)) {
  simple <- (f(2 + h, 4) - f(2, 4)) / h
  double <- (f(2 + h, 4) - f(2 - h, 4)) / (2 * h)
  cat(sprintf("h = %.0e : simple %.7f  double %.7f\n",
              h, simple, double))
}
# le cout autour du meilleur reglage
cat("cout en (4, 2) :", f(4, 2), "\n")
for (e in c(-0.2, -0.1, 0.1, 0.2))
  cat(sprintf("erreur de %+.0f %% : cout %.3f, soit %+.1f %%\n",
              100 * e, f(4 * (1 + e), 2 * (1 + e)),
              100 * (f(4 * (1 + e), 2 * (1 + e)) / 12 - 1)))
