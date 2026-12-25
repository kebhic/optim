# OPTIM, Programmation linéaire : méthodes et sensibilité, chapitre 6 : dualité et prix fictifs. Données fictives.

A <- rbind(c(1, 2, 1), c(1, 3, 2), c(1, 3, 1))
b <- c(40, 70, 80); gain <- c(4, 9, 6)
# les contraintes de l'acheteur : M y >= g
M <- rbind(t(A), diag(3)); g <- c(gain, 0, 0, 0)
offres <- NULL
choix <- combn(6, 3)
for (k in seq_len(ncol(choix))) {
  i <- choix[, k]
  if (abs(det(M[i, ])) < 1e-9) next
  y <- solve(M[i, ], g[i])
  if (all(M %*% y >= g - 1e-9)) offres <- rbind(offres, y)
}
offres <- unique(round(offres, 9))
colnames(offres) <- c("tomates", "cuisson", "mise")
rownames(offres) <- paste("offre", seq_len(nrow(offres)))
print(cbind(offres, total = drop(offres %*% b)))
# le meilleur gain, selon la quantité de tomates
valeur <- function(t) min(offres %*% c(t, 70, 80))
print(sapply(c(0, 20, 35, 40, 60, 70, 90), valeur))
