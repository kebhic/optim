# OPTIM, Gestion de projet : PERT et CPM, chapitre 3 : marges et chemin critique. Données fictives.

duree <- c(A = 3, B = 4, C = 8, D = 2, E = 6,
           F = 5, G = 3, H = 2, I = 4, J = 1)
liens <- c("AB", "AD", "BC", "BF", "BI", "CH",
           "DE", "EH", "FG", "GJ", "HJ")
de <- substr(liens, 1, 1); vers <- substr(liens, 2, 2)
marges <- function(duree) {
  tot <- tard <- libre <- 0 * duree; x <- names(duree)
  for (j in x) tot[j] <- max(0, (tot + duree)[de[vers == j]])
  fin <- max(tot + duree)
  for (j in rev(x)) {
    k <- vers[de == j]
    tard[j]  <- min(fin, tard[k]) - duree[j]
    libre[j] <- min(fin, tot[k]) - tot[j] - duree[j]
  }
  list(fin = fin, dates = rbind(tot, tard,
                                totale = tard - tot, libre))
}
m <- marges(duree); print(m$dates)
cat("critiques :", names(which(m$dates["totale", ] == 0)), "\n")
