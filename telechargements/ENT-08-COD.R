# OPTIM, Programmation en nombres entiers, chapitre 8 : localiser des installations. Données fictives.

ouvrir <- c(10, 8, 9, 12)
taille <- 14
livrer <- rbind(c(3, 9, 5, 2, 2, 8), c(4, 10, 8, 8, 8, 10),
                c(2, 10, 6, 12, 3, 4), c(8, 6, 2, 2, 11, 1))
camions <- c(6, 4, 3, 7, 2, 4)
# toutes les facons de donner un depot a chaque commune : 4^6
A <- as.matrix(expand.grid(rep(list(1:4), 6)))
cout <- rowSums(sapply(1:6, function(j) livrer[A[, j], j]))
charge <- sapply(1:4, function(i) (A == i) %*% camions)
utile <- sapply(1:4, function(i) rowSums(A == i) > 0)
cout <- cout + as.vector(utile %*% ouvrir)
possible <- apply(charge, 1, max) <= taille
cat("Plans :", nrow(A), " possibles :", sum(possible), "\n")
montrer <- function(k, titre) {
  cat(titre, ": cout", cout[k], "\n")
  cat("   depot de chaque commune :", paste0("D", A[k, ]), "\n")
  cat("   charges :", charge[k, ], "\n")
}
montrer(which.min(cout), "Sans limite de taille")
bons <- which(possible)
montrer(bons[which.min(cout[bons])], "Avec la taille 14")
# le meilleur cout pour chaque taille
plus <- apply(charge, 1, max)
for (t in 13:18)
  cat("taille", t, ": cout", min(cout[plus <= t]), "\n")
