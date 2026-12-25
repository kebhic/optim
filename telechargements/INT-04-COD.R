# OPTIM, Introduction à la recherche opérationnelle, chapitre 4 : le domaine réalisable et la méthode graphique. Données fictives.

A <- rbind(c(1, 2), c(3, 14), c(-1, 0), c(0, -1))
b <- c(40, 168, 0, 0)
gain <- c(300, 800)
for (k in combn(4, 2, simplify = FALSE)) {
  if (abs(det(A[k, ])) < 1e-9) next         # droites parallèles
  p <- solve(A[k, ], b[k])
  if (all(A %*% p <= b + 1e-9))
    cat("sommet", round(p, 3), " gain", sum(gain * p), "\n")
}
