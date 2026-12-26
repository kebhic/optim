# OPTIM, Graphes, flots et réseaux, chapitre 1 : modéliser par un graphe. Données fictives.

routes <- c("RA","RB","AC","BC","AD","BE","CD","CE","DH","EH")
lieux <- c("R","A","B","C","D","E","H")
a <- substr(routes, 1, 1); b <- substr(routes, 2, 2)
# la matrice : 1 s'il y a une route, 0 sinon
M <- matrix(0, 7, 7, dimnames = list(lieux, lieux))
M[cbind(a, b)] <- 1; M[cbind(b, a)] <- 1
print(M)
print(rowSums(M))                  # le degre de chaque lieu
cat("Somme des degres :", sum(M), "\n")
atteint <- function(M, depart) {   # marquer de proche en proche
  marques <- depart
  repeat {
    suite <- colSums(M[marques, , drop = FALSE]) > 0
    tous <- union(marques, lieux[suite])
    if (length(tous) == length(marques)) return(marques)
    marques <- tous
  }
}
coupee <- sapply(seq_along(routes), function(k) {
  N <- M; N[a[k], b[k]] <- 0; N[b[k], a[k]] <- 0
  length(atteint(N, "R"))
})
cat("Lieux atteints, si une route est coupee :", coupee, "\n")
