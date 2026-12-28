# OPTIM, Algorithmes de l'optimisation non linéaire, chapitre 3 : méthode de Newton. Données fictives.

# un seul reglage : f(x) = x + 4 + 16/x, minimum en 4
x <- 3
for (k in 0:4) {
  cat(sprintf("etape %d : x = %.10f  erreur %.1e\n",
              k, x, abs(x - 4)))
  x <- x - (1 - 16 / x^2) / (32 / x^3)
}
# deux reglages : le sechoir
pentes <- function(p) c(1 - 32 / (p[1]^2 * p[2]),
                        2 - 32 / (p[1] * p[2]^2))
hessienne <- function(p) {
  a <- 2 / (p[1]^3 * p[2])
  b <- 1 / (p[1] * p[2])^2
  c <- 2 / (p[1] * p[2]^3)
  32 * matrix(c(a, b, b, c), 2)
}
f <- function(p) p[1] + 2 * p[2] + 32 / (p[1] * p[2])
newton <- function(p, n) {
  for (k in 0:n) {
    cat(sprintf("%d : (%.4f ; %.4f)  cout %.4f  erreur %.1e\n",
                k, p[1], p[2], f(p), max(abs(p - c(4, 2)))))
    p <- p + solve(hessienne(p), -pentes(p))
  }
}
cat("depart (3 ; 2.5)\n"); newton(c(3, 2.5), 4)
cat("depart (2 ; 4)\n"); newton(c(2, 4), 7)
cat("depart (8 ; 4)\n"); newton(c(8, 4), 1)
