# OPTIM, Programmation en nombres entiers, chapitre 2 : relaxation et bornes. Données fictives.

ouvrir <- c(10, 8, 9, 12)
livrer <- matrix(c(3,  9, 5,  2,  2,  8,
                   4, 10, 8,  8,  8, 10,
                   2, 10, 6, 12,  3,  4,
                   8,  6, 2,  2, 11,  1), 4, byrow = TRUE,
  dimnames = list(paste0("D", 1:4), paste0("C", 1:6)))
# limite faible : chacun paie 1/6 du depot
part <- livrer + ouvrir / 6
print(round(part, 2))
cat("Limite faible :", round(sum(apply(part, 2, min)), 2),
    "\n")
# limite forte : on verifie les prix
v <- c(4, 9, 6, 3, 9, 5)
gain <- pmax(matrix(v, 4, 6, byrow = TRUE) - livrer, 0)
dimnames(gain) <- dimnames(livrer)
print(cbind(gain, total = rowSums(gain), ouvrir))
cat("Prix permis :", all(rowSums(gain) <= ouvrir), "\n")
cat("Limite forte :", sum(v), "\n")
