# OPTIM, Algorithmes de l'optimisation non linéaire, chapitre 8 : méthodes de pénalité. Données fictives.

# le sechoir : f, le depassement de la limite, et trois amendes
f <- function(p) if (min(p) > 0)
  p[1] + 2 * p[2] + 32 / (p[1] * p[2]) else 1e10
trop <- function(p) max(0, 3 * p[1] + 2 * p[2] - 10)
resoudre <- function(cout, depart) {
  o <- list(reltol = 1e-14, maxit = 5000)
  for (k in 1:3)                       # on relance pour etre precis
    depart <- optim(depart, cout, control = o)$par
  depart
}
cat("amende au carre\n"); p <- c(4, 2)
for (M in c(1, 10, 100, 1000)) {
  p <- resoudre(function(p) f(p) + M / 2 * trop(p)^2, p)
  cat(sprintf("M = %4g : (%.3f ; %.3f) depasse %.3f prix %.3f\n",
              M, p[1], p[2], trop(p), M * trop(p)))
}
cat("amende proportionnelle\n")
for (M in c(0.5, 0.9, 1.1, 2)) {
  p <- resoudre(function(p) f(p) + M * trop(p), c(4, 2))
  cat(sprintf("M = %4g : (%.3f ; %.3f) depasse %.3f\n",
              M, p[1], p[2], trop(p)))
}
cat("lagrangien augmente, M = 10\n")
p <- c(4, 2); m <- 0; M <- 10
prix <- function(p) max(0, m + M * (3 * p[1] + 2 * p[2] - 10))
for (k in 1:4) {
  p <- resoudre(function(p) f(p) + prix(p)^2 / (2 * M), p)
  m <- prix(p)
  cat(sprintf("tour %d : (%.4f ; %.4f) prix %.4f\n",
              k, p[1], p[2], m))
}
