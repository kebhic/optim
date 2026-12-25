# OPTIM, Programmation linéaire : méthodes et sensibilité, chapitre 1 : formuler un programme linéaire. Données fictives.

library(lpSolve)
A <- rbind(tomates = c(1, 2, 1), cuisson = c(1, 3, 2),
           boite = c(1, 3, 1))
b <- c(40, 70, 80)
gain <- c(jus = 4, concentre = 9, sauce = 6)
s <- lp("max", gain, A, "<=", b)
setNames(s$solution, names(gain))
s$objval
b - drop(A %*% s$solution)
