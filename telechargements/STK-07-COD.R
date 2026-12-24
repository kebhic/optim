# OPTIM, Gestion des stocks, chapitre 7 : le vendeur de journaux. Données fictives.

set.seed(7)
n <- 100000
D <- pmax(0, round(rnorm(n, 100, 20)))   # demandes de n jours
profit <- function(Q) mean(40 * pmin(D, Q) - 10 * Q)
Q <- 60:150
g <- sapply(Q, profit)
Q[which.max(g)]
round(sapply(c(80, 100, 113, 147), profit))
