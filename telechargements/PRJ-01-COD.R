# OPTIM, Gestion de projet : PERT et CPM, chapitre 1 : décrire un projet par un réseau. Données fictives.

# les liens : "AB" veut dire que A finit avant B
liens <- c("AB", "AD", "BC", "BF", "BI", "CH",
           "DE", "EH", "FG", "GJ", "HJ")
avant <- substr(liens, 1, 1); apres <- substr(liens, 2, 2)
reste <- LETTERS[1:10]; niveau <- 0
while (length(reste) > 0) {
  # libre : aucun lien n'arrive d'une tache qui reste
  bloque <- apres[avant %in% reste]
  libre <- setdiff(reste, bloque)
  if (length(libre) == 0) stop("il y a un cercle")
  niveau <- niveau + 1
  cat("niveau", niveau, ":", libre, "\n")
  reste <- setdiff(reste, libre)
}
