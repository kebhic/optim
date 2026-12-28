# OPTIM, Algorithmes de l'optimisation non linéaire, chapitre 6 : descente par coordonnées. Données fictives.

# le sechoir : un reglage a la fois
f <- function(x, y) x + 2 * y + 32 / (x * y)
y <- 4
for (k in 1:5) {
  x <- sqrt(32 / y)
  y <- sqrt(16 / x)
  cat(sprintf("tour %d : (%.4f ; %.4f) cout %.4f\n",
              k, x, y, f(x, y)))
}
# le lasso : colonnes de X de longueur 1
seuil <- function(z, s) sign(z) * max(abs(z) - s, 0)
lasso <- function(X, v, s, tol = 1e-8) {
  b <- numeric(ncol(X)); r <- v; k <- 0
  repeat {
    avant <- b; k <- k + 1
    for (j in seq_along(b)) {
      z <- sum(X[, j] * r) + b[j]
      nouveau <- seuil(z, s)
      r <- r - X[, j] * (nouveau - b[j])
      b[j] <- nouveau
    }
    if (max(abs(b - avant)) < tol) break
  }
  list(b = b, tours = k)
}
X <- cbind(c(1, 1, 1, 1), c(1, 1, 1, -1)) / 2
v <- c(2, 1, 2, 1)
for (s in c(0, 0.4, 1, 3)) {
  m <- lasso(X, v, s)
  cat("penalite", s, ":", round(m$b, 4), " en", m$tours, "tours\n")
}
