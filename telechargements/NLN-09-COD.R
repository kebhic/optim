# OPTIM, Algorithmes de l'optimisation non linéaire, chapitre 9 : barrières et points intérieurs. Données fictives.

f <- function(p) p[1] + 2 * p[2] + 32 / (p[1] * p[2])
pentes <- function(p) c(1 - 32 / (p[1]^2 * p[2]),
                        2 - 32 / (p[1] * p[2]^2))
hess <- function(p) {
  b <- 32 / (p[1] * p[2])^2
  matrix(c(64 / (p[1]^3 * p[2]), b, b, 64 / (p[1] * p[2]^3)), 2)
}
A <- rbind(c(3, 2), c(1, 0)); b <- c(10, 1.6)   # deux limites
marges <- function(p) b - as.vector(A %*% p)
cout <- function(p, t)                          # avec la barriere
  if (min(p, marges(p)) <= 0) Inf else
    f(p) - t * sum(log(marges(p)))
newton <- function(p, t) {
  repeat {
    s <- marges(p)
    g <- pentes(p) + as.vector(t(A) %*% (t / s))
    H <- hess(p) + t(A) %*% (t / s^2 * A)
    d <- -solve(H, g); u <- 1
    if (-sum(g * d) < 1e-10) return(p)
    but <- function(u) cout(p, t) + 1e-4 * u * sum(g * d)
    while (cout(p + u * d, t) > but(u)) u <- u / 2   # pas de saut
    p <- p + u * d
  }
}
p <- c(1, 1)
for (t in c(10, 1, 0.1, 0.01, 0.001)) {
  p <- newton(p, t); s <- marges(p)
  ecart <- f(p) - f(c(1.6, 2.6))
  cat(sprintf("t = %6g : (%.4f ; %.4f) prix %.3f %.3f ecart %.4f\n",
              t, p[1], p[2], t / s[1], t / s[2], ecart))
}
# la fonction constrOptim de R utilise aussi une barriere
r <- constrOptim(c(1, 1), f, pentes, ui = -A, ci = -b)
cat("constrOptim :", round(r$par, 3), "\n")
