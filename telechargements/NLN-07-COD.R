# OPTIM, Algorithmes de l'optimisation non linéaire, chapitre 7 : conditions KKT. Données fictives.

# faire payer la puissance m dinars (en milliers) par unite
f <- function(x, y) x + 2 * y + 32 / (x * y)
choix <- function(m) {
  a <- 1 + 3 * m; b <- 2 + 2 * m      # nouveaux prix des boutons
  c((32 * b / a^2)^(1 / 3), (32 * a / b^2)^(1 / 3))
}
puissance <- function(p) 3 * p[1] + 2 * p[2]
prix <- function(L) {                 # le prix qui fait respecter L
  if (puissance(choix(0)) <= L) return(0)
  uniroot(function(m) puissance(choix(m)) - L, c(0, 100),
          tol = 1e-12)$root
}
for (L in c(8, 9, 10, 10.1, 12, 14, 16, 18)) {
  m <- prix(L); p <- choix(m)
  cat(sprintf("limite %4.1f : (%.2f ; %.2f) cout %.3f prix %.3f\n",
              L, p[1], p[2], f(p[1], p[2]), m))
}
