# OPTIM, Introduction à la recherche opérationnelle, chapitre 8 : un projet complet. Données fictives.

library(lpSolve)
cout <- rbind(A = c(1, 6, 5, 9), B = c(5, 2, 3, 2),
              C = c(7, 2, 2, 4), perte = 15)
place <- c(100, 100, 120); ouvrir <- c(200, 400, 250)
q <- c(30, 20, 30, 40)
total <- function(z, s) {
  t <- lp.transport(cout, "min", rep("<=", 4), c(place * z, 1000),
                    rep("=", 4), round(q * s))
  sum(ouvrir * z) + t$objval
}
choix <- list(A = c(1, 0, 0), B = c(0, 1, 0), C = c(0, 0, 1),
              AB = c(1, 1, 0), AC = c(1, 0, 1), BC = c(0, 1, 1),
              ABC = c(1, 1, 1))
ligne <- function(z) sapply(c(0.8, 1, 1.2), total, z = z)
table <- t(sapply(choix, ligne))
cbind(table, moyenne = round(rowMeans(table)))
