# OPTIM, Programmation en nombres entiers, chapitre 1 : modéliser avec des variables binaires. Données fictives.

ouvrir <- c(10, 8, 9, 12)
livrer <- matrix(c(3,  9, 5,  2,  2,  8,
                   4, 10, 8,  8,  8, 10,
                   2, 10, 6, 12,  3,  4,
                   8,  6, 2,  2, 11,  1), 4, byrow = TRUE)
Y <- as.matrix(expand.grid(D1 = 0:1, D2 = 0:1, D3 = 0:1,
                           D4 = 0:1))[-1, ]   # 15 choix
cout <- apply(Y, 1, function(y) {
  o <- y == 1
  sum(ouvrir[o]) +
    sum(apply(livrer[o, , drop = FALSE], 2, min)) })
meilleur <- function(texte, permis, aide = 0) {
  z <- (cout - aide)[permis]
  y <- Y[permis, , drop = FALSE][which.min(z), ]
  cat(sprintf("%-24s %2d choix, %d : %s\n", texte,
      sum(permis), min(z),
      paste(names(y)[y == 1], collapse = " "))) }
y <- as.data.frame(Y)
meilleur("sans regle", y$D1 >= 0)
meilleur("pas D3 et D4", y$D3 + y$D4 <= 1)
meilleur("si D4, alors D1", y$D4 <= y$D1)
meilleur("D1 ou D2", y$D1 + y$D2 >= 1)
meilleur("un seul depot", rowSums(y) <= 1)
meilleur("budget de 20", Y %*% ouvrir <= 20)
meilleur("aide de 2, D1 et D4", y$D1 >= 0,
         2 * y$D1 * y$D4)
