# OPTIM, Gestion des stocks, chapitre 6 : le stock de sécurité. Données fictives.

set.seed(6)
n <- 100000
X <- replicate(n, sum(rpois(15, 4)))   # ventes de 15 jours
round(c(moyenne = mean(X), ecart_type = sd(X)), 2)
r <- c(60, 70, 73, 78)
modele <- round(pnorm((r - 60) / sqrt(60)), 3)
cycles <- sapply(r, function(a) round(mean(X <= a), 3))
manque <- sapply(r, function(a) mean(pmax(X - a, 0)))
servie <- round(1 - manque / 200, 4)
data.frame(r, modele, cycles, servie)
