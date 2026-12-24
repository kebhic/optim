# OPTIM, Gestion des stocks, chapitre 4 : le point de commande. Données fictives.

simuler <- function(L, r, Q = 200, d = 4, J = 2000) {
  stock <- d * L + Q                 # assez pour commencer
  arrive <- numeric(J + L + 1); route <- 0; mini <- stock
  for (j in 1:J) {
    stock <- stock + arrive[j]; route <- route - arrive[j]
    if (stock + route <= r) {        # la position decide
      arrive[j + L] <- Q; route <- route + Q
    }
    stock <- stock - d; mini <- min(mini, stock)
  }
  mini
}
plus_petit <- function(L) {
  r <- 0
  while (simuler(L, r) < 0) r <- r + 1
  r
}
sapply(c("15" = 15, "70" = 70, "120" = 120), plus_petit)
