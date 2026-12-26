# OPTIM, Gestion de projet : PERT et CPM, chapitre 8 : plusieurs projets. Données fictives.

duree   <- c(E = 6, C = 20, S = 10)      # ecole, creche, salle
attente <- c(E = 20, C = 48, S = 20)     # cout par semaine
promis  <- c(E = 8, C = 22, S = 30)
bilan <- function(ordre) {
  fin <- cumsum(duree[ordre])
  c(fin[names(duree)], cout = sum(attente[ordre] * fin),
    pire = max(fin - promis[ordre]))
}
ordres <- list(c("C","E","S"), c("C","S","E"), c("E","C","S"),
               c("E","S","C"), c("S","C","E"), c("S","E","C"))
tableau <- t(sapply(ordres, bilan))
rownames(tableau) <- sapply(ordres, paste, collapse = " ")
print(tableau)
cat("Smith :", names(sort(-attente / duree)), "\n")
cat("Dates :", names(sort(promis)), "\n")
