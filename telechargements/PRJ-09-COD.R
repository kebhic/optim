# OPTIM, Gestion de projet : PERT et CPM, chapitre 9 : choisir un portefeuille de projets. Données fictives.

cout   <- c(S = 40, P = 50, T = 40, B = 20, M = 20, R = 10)
valeur <- c(S = 58, P = 69, T = 59, B = 25, M = 32, R = 17)
budgets <- seq(0, 100, by = 10)
# une ligne par budget, une colonne par projet ajoute
colonnes <- c("rien", names(cout))
tableau <- matrix(0, length(budgets), 7,
                  dimnames = list(budgets, colonnes))
for (i in 1:6) for (b in seq_along(budgets)) {
  sans <- tableau[b, i]
  k <- b - cout[i] / 10            # la ligne du budget qui reste
  avec <- if (k >= 1) valeur[i] + tableau[k, i] else 0
  tableau[b, i + 1] <- max(sans, avec)
}
print(tableau)
# relire le tableau depuis la fin
b <- length(budgets); garde <- c()
for (i in 6:1) if (tableau[b, i + 1] > tableau[b, i]) {
  garde <- c(names(cout)[i], garde); b <- b - cout[i] / 10
}
cat("on garde :", garde, " valeur", sum(valeur[garde]), "\n")
