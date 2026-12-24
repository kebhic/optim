# OPTIM, Gestion des stocks, chapitre 8 : suivi continu, suivi périodique. Données fictives.

set.seed(8)
R <- 50; L <- 15; S <- 287
J <- 2000 * R
ventes <- rpois(J, 4)
stock <- S; route <- 0; recu <- numeric(J + L)
avant <- c(); total <- 0
for (j in 1:J) {
  if (recu[j] > 0) avant <- c(avant, stock)  # avant livraison
  stock <- stock + recu[j]; route <- route - recu[j]
  if (j %% R == 1) {                         # jour de controle
    q <- S - stock - route
    recu[j + L] <- q; route <- route + q
  }
  total <- total + stock - ventes[j] / 2
  stock <- stock - ventes[j]
}
round(c(service = mean(avant >= 0), stock_moyen = total / J), 3)
