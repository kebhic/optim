# OPTIM, Gestion de projet : PERT et CPM, chapitre 2 : calculer les dates. Données fictives.

duree <- c(A = 3, B = 4, C = 8, D = 2, E = 6,
           F = 5, G = 3, H = 2, I = 4, J = 1)
liens <- c("AB", "AD", "BC", "BF", "BI", "CH",
           "DE", "EH", "FG", "GJ", "HJ")
de <- substr(liens, 1, 1); vers <- substr(liens, 2, 2)
tot <- tard <- 0 * duree
# les lettres sont deja dans un ordre possible
for (x in names(duree)) {
  p <- de[vers == x]
  tot[x] <- max(0, tot[p] + duree[p])
}
fin <- max(tot + duree)
for (x in rev(names(duree))) {
  q <- vers[de == x]
  tard[x] <- min(fin, tard[q]) - duree[x]
}
print(rbind(duree, tot, tard)); cat("fin :", fin, "\n")
