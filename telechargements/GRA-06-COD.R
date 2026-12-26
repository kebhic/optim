# OPTIM, Graphes, flots et réseaux, chapitre 6 : le problème de transport. Données fictives.

prix <- matrix(c(2, 8, 8, 4,
                 6, 5, 1, 9,
                 9, 4, 8, 1), 3, byrow = TRUE,
               dimnames = list(c("A","B","C"), paste0("V", 1:4)))
offre <- c(60, 30, 30); demande <- c(30, 10, 40, 40)
plan <- matrix(c(30,  0, 10, 20,
                  0,  0, 30,  0,
                  0, 10,  0, 20), 3, byrow = TRUE,
               dimnames = dimnames(prix))
cat("Offres :", all(rowSums(plan) == offre),
    " Demandes :", all(colSums(plan) == demande), "\n")
cat("Cout :", sum(prix * plan), "\n")
p <- c(A = 0, B = 7, C = 3)            # prix au depart
q <- c(2, 7, 8, 4)        # prix a l'arrivee
ecart <- prix - outer(-p, q, "+")      # cout moins gain
print(ecart)
cat("Routes utilisees, ecart nul :",
    all(ecart[plan > 0] == 0), "\n")
cat("Aucun ecart negatif :", all(ecart >= 0), "\n")
cat("Limite par les prix :",
    sum(q * demande) - sum(p * offre), "\n")
