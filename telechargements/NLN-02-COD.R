# OPTIM, Algorithmes de l'optimisation non linéaire, chapitre 2 : descente de gradient. Données fictives.

f <- function(p) p[1] + 2 * p[2] + 32 / (p[1] * p[2])
pentes <- function(p) c(1 - 32 / (p[1]^2 * p[2]),
                        2 - 32 / (p[1] * p[2]^2))
descendre <- function(p, pas, maxi = 200, montrer = 0) {
  for (k in 1:maxi) {
    p <- p - pas * pentes(p)
    if (min(p) <= 0) return("sort du domaine")
    if (k <= montrer) cat(sprintf(
      "etape %d : (%.3f ; %.3f)  cout %.3f\n", k, p[1], p[2], f(p)))
    if (max(abs(p - c(4, 2))) < 0.01) return(paste(k, "etapes"))
  }
  "n'arrive pas"
}
r <- descendre(c(2, 4), 0.5, montrer = 5)
for (pas in c(0.1, 0.3, 0.5, 0.8, 0.9, 1, 3))
  cat("pas", pas, ":", descendre(c(2, 4), pas), "\n")
# courbures extremes au minimum, et meilleur pas
H <- matrix(c(0.5, 0.5, 0.5, 2), 2)
l <- eigen(H)$values
cat("courbures :", round(l, 4),
    " rapport :", round(l[1] / l[2], 2), "\n")
cat("meilleur pas :", 2 / sum(l), " limite :", round(2 / l[1], 3),
    " facteur :", round((l[1] - l[2]) / sum(l), 3), "\n")
