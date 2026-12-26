# OPTIM, Graphes, flots et réseaux, chapitre 7 : le problème d'affectation. Données fictives.

heures <- matrix(c(7, 3, 5, 4,
                   2, 7, 3, 5,
                   2, 3, 5, 8,
                   9, 7, 3, 6), 4, byrow = TRUE,
  dimnames = list(c("A","B","C","D"), paste0("R", 1:4)))
u <- c(3, 3, 3, 3)                # nombres des lignes
v <- c(-1, 0, 0, 1)               # nombres des colonnes
ecart <- heures - outer(u, v, "+")
print(ecart)
choix <- c(4, 1, 2, 3)            # A R4, B R1, C R2, D R3
cases <- cbind(1:4, choix)
cat("Une reparation chacun :", !any(duplicated(choix)), "\n")
cat("Aucun ecart negatif :", all(ecart >= 0), "\n")
cat("Ecarts du choix :", ecart[cases], "\n")
cat("Total du choix :", sum(heures[cases]), "\n")
cat("Somme des prix :", sum(u) + sum(v), "\n")
