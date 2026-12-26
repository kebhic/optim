# OPTIM, Programmation linéaire : méthodes et sensibilité, chapitre 9 : études de cas. Données fictives.

# colonnes : orge, soja, son ; lignes : proteines, energie, poids
N    <- rbind(c(0.10, 0.45, 0.15), c(3, 2.5, 1.5), c(1, 1, 1))
prix <- c(40, 100, 20)
b    <- c(18, 260, 100)
x <- solve(N, b)
y <- solve(t(N), prix)
cat("recette :", x, "\n")
cat("cout    :", sum(prix * x), "\n")
cat("prix fictifs :", y, "\n")
cat("preuve  :", sum(y * b), "\n")
mais <- c(0.09, 3.3, 1)
cat("le mais vaut :", sum(y * mais), "\n")
# avec du mais a 43 : il remplace l'orge
N2 <- cbind(N[, 2:3], mais); p2 <- c(100, 20, 43)
x2 <- solve(N2, b); y2 <- solve(t(N2), p2)
cat("recette :", x2, " cout :", sum(p2 * x2), "\n")
cat("l'orge vaut maintenant :", round(sum(y2 * N[, 1]), 2), "\n")
