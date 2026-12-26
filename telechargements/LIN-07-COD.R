# OPTIM, Programmation linéaire : méthodes et sensibilité, chapitre 7 : analyse de sensibilité. Données fictives.

rapport <- function(A, b, gain, base) {
  m <- nrow(A); n <- ncol(A)
  Tout <- cbind(A, diag(m)); g <- c(gain, rep(0, m))
  Inv <- solve(Tout[, base])
  plan <- drop(Inv %*% b)
  prix <- drop(g[base] %*% Inv)
  Tab <- Inv %*% Tout                       # le tableau final
  net <- g - drop(prix %*% Tout)
  hors <- setdiff(1:(n + m), base)
  bornes <- function(q, d) c(baisse = max(-Inf, q[d > 0]),
                             hausse = min(Inf, q[d < 0]))
  G <- t(sapply(1:n, function(j) {
    if (!(j %in% base)) return(c(baisse = -Inf, hausse = -net[j]))
    ligne <- Tab[match(j, base), hors]
    bornes(net[hors] / ligne, ligne)
  }))
  R <- t(sapply(1:m, function(k)
    bornes(-plan / Inv[, k], Inv[, k])))
  rownames(G) <- c("jus", "concentre", "sauce")[1:n]
  rownames(R) <- c("tomates", "cuisson", "mise")[1:m]
  list(gains = cbind(valeur = gain, de = gain + G[, 1],
                     a = gain + G[, 2]),
       ressources = cbind(valeur = b, prix = prix,
                          de = b + R[, 1], a = b + R[, 2]))
}
A <- rbind(c(1, 2, 1), c(1, 3, 2), c(1, 3, 1))
rapport(A, c(40, 70, 80), c(4, 9, 6), c(1, 3, 6))
