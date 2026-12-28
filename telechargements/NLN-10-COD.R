# OPTIM, Algorithmes de l'optimisation non linéaire, chapitre 10 : programmation quadratique successive. Données fictives.

f <- function(p) p[1] + 2 * p[2] + 32 / (p[1] * p[2])
pentes <- function(p) c(1 - 32 / (p[1]^2 * p[2]),
                        2 - 32 / (p[1] * p[2]^2))
hess <- function(p) {
  b <- 32 / (p[1] * p[2])^2
  matrix(c(64 / (p[1]^3 * p[2]), b, b, 64 / (p[1] * p[2]^3)), 2)
}
g <- function(p) 3 * p[1]^2 + 2 * p[2]^2 - 20   # limite courbe
pente_g <- function(p) c(6 * p[1], 4 * p[2])
hess_g <- diag(c(6, 4))
petit <- function(H, u, a, s) {  # min u.d + d.Hd/2, a.d <= s
  d <- -solve(H, u)
  if (sum(a * d) <= s) return(c(d, 0))
  solve(rbind(cbind(H, a), c(a, 0)), c(-u, s))  # limite touchee
}
suite <- function(p, avec, n) {
  prix <- 0; erreurs <- c()
  for (k in 1:n) {
    H <- hess(p) + avec * prix * hess_g
    r <- petit(H, pentes(p), pente_g(p), -g(p))
    p <- p + r[1:2]; prix <- r[3]
    erreurs <- c(erreurs, max(abs(p - 2)))
    if (avec) cat(sprintf("%d (%.4f ; %.4f) prix %.4f %s %.4f\n",
                          k, p[1], p[2], prix, "limite", g(p)))
  }
  erreurs
}
avec <- suite(c(4, 2), 1, 5)
sans <- suite(c(4, 2), 0, 12)
cat("avec :", sprintf("%.0e", avec), "\n")
cat("sans :", sprintf("%.0e", sans[c(1:5, 12)]), "\n")
cat("rapport des dernieres erreurs :", round(sans[12] / sans[11], 2),
    "\n")
