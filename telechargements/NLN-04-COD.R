# OPTIM, Algorithmes de l'optimisation non linéaire, chapitre 4 : méthodes de quasi-Newton. Données fictives.

f <- function(p) if (min(p) > 0)
  p[1] + 2 * p[2] + 32 / (p[1] * p[2]) else Inf
pentes <- function(p) c(1 - 32 / (p[1]^2 * p[2]),
                        2 - 32 / (p[1] * p[2]^2))
bfgs <- function(p, montrer = FALSE) {
  B <- diag(2); g <- pentes(p); k <- 0
  while (max(abs(p - c(4, 2))) >= 0.01) {
    d <- -B %*% g; t <- 1
    while (f(p + t * d) > f(p) + 1e-4 * t * sum(g * d)) t <- t / 2
    s <- t * d; p <- p + s
    y <- pentes(p) - g; g <- g + y; k <- k + 1
    r <- sum(s * y)
    if (r > 0) {                      # sinon, on garde B
      M <- diag(2) - s %*% t(y) / r
      B <- M %*% B %*% t(M) + s %*% t(s) / r
    }
    if (montrer) cat(sprintf(
      "%d : (%.3f ; %.3f) cout %.4f | B = %.2f %.2f %.2f\n",
      k, p[1], p[2], f(p), B[1, 1], B[1, 2], B[2, 2]))
  }
  k
}
k <- bfgs(c(2, 4), montrer = TRUE)
for (d in list(c(8, 4), c(1, 1), c(9, 0.5)))
  cat("depart", d, ":", bfgs(d), "etapes\n")
# la fonction optim de R contient aussi BFGS
r <- optim(c(2, 4), f, pentes, method = "BFGS")
cat("optim :", round(r$par, 3), " cout", round(r$value, 4), "\n")
# ajuster une courbe de ventes avec nls (Gauss-Newton)
v <- data.frame(t = c(1, 2, 3, 4, 6), y = c(40, 62, 79, 86, 96))
m <- nls(y ~ a * (1 - exp(-b * t)), v,
         start = list(a = 80, b = 0.3))
print(round(summary(m)$coefficients[, 1:2], 3))
