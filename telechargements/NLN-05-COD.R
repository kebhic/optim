# OPTIM, Algorithmes de l'optimisation non linéaire, chapitre 5 : régions de confiance. Données fictives.

f <- function(p) if (min(p) > 0)
  p[1] + 2 * p[2] + 32 / (p[1] * p[2]) else Inf
pentes <- function(p) c(1 - 32 / (p[1]^2 * p[2]),
                        2 - 32 / (p[1] * p[2]^2))
hess <- function(p) {
  b <- 32 / (p[1] * p[2])^2
  matrix(c(64 / (p[1]^3 * p[2]), b, b, 64 / (p[1] * p[2]^3)), 2)
}
# meilleur point du cercle (hessienne de courbures positives)
cercle <- function(g, H, R) {
  d <- function(m) -solve(H + m * diag(2), g)
  trop <- function(m) sqrt(sum(d(m)^2)) - R
  if (trop(0) <= 0) return(d(0))
  d(uniroot(trop, c(0, sqrt(sum(g^2)) / R), tol = 1e-10)$root)
}
p <- c(8, 4); R <- 1; k <- 0
while (max(abs(p - c(4, 2))) >= 0.01) {
  g <- pentes(p); H <- hess(p); d <- cercle(g, H, R); k <- k + 1
  prevue <- -sum(g * d) - sum(d * (H %*% d)) / 2
  rho <- (f(p) - f(p + d)) / prevue
  cat(sprintf("essai %d : rayon %g, rho = %.2f, %s\n", k, R, rho,
              if (rho > 0.1) "on avance" else "on refuse"))
  bord <- sqrt(sum(d^2)) > 0.999 * R
  if (rho < 0.25) R <- R / 2
  if (rho > 0.75 && bord) R <- 2 * R
  if (rho > 0.1) p <- p + d
}
cat("arrivee :", round(p, 2), " cout", round(f(p), 2), "\n")
# les ventes, avec un mauvais depart : la fonction nls echoue
v <- data.frame(t = c(1, 2, 3, 4, 6), y = c(40, 62, 79, 86, 96))
m <- try(nls(y ~ a * (1 - exp(-b * t)), v,
             start = list(a = 100, b = 4)), silent = TRUE)
cat("nls :", if (inherits(m, "try-error")) "echec" else "ok", "\n")
