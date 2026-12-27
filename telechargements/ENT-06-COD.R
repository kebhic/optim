# OPTIM, Programmation en nombres entiers, chapitre 6 : le sac à dos. Données fictives.

cout <- c(2, 2, 4, 6, 3); gain <- c(14, 12, 17, 21, 8)
B <- 10
# V[b + 1, k + 1] : meilleur gain, budget b, projets 1 a k
V <- matrix(0, B + 1, 6,
            dimnames = list(0:B, c("aucun", paste0("P", 1:5))))
for (k in 1:5) for (b in 0:B) {
  V[b + 1, k + 1] <- V[b + 1, k]               # sans P_k
  if (b >= cout[k])                            # avec P_k
    V[b + 1, k + 1] <- max(V[b + 1, k],
                           V[b - cout[k] + 1, k] + gain[k])
}
print(V)
# on relit le tableau, du dernier projet au premier
b <- B; choix <- c()
for (k in 5:1) if (V[b + 1, k + 1] > V[b + 1, k]) {
  choix <- c(k, choix); b <- b - cout[k]
}
cat("Projets :", paste0("P", choix), " gain :", V[B + 1, 6],
    " budget non utilise :", b, "\n")
