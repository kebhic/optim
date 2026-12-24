# OPTIM, Gestion des stocks, chapitre 1 : pourquoi garder un stock. Données fictives.

E <- rep(200, 6)
A <- c(100, 150, 200, 300, 250, 200)
B <- c(300, 250, 200, 200, 150, 100)
depart <- function(E, V) max(0, cumsum(V) - cumsum(E))
c(annee_A = depart(E, A), annee_B = depart(E, B))

fin <- cumsum(E) - cumsum(A)
debut <- c(0, fin[-6])
moyen <- (debut + fin) / 2
rbind(fin, moyen)
c(garde = 25 * sum(moyen),
  ecarts = sum(abs(diff(c(200, A)))))
