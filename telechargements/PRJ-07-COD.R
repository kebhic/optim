# OPTIM, Gestion de projet : PERT et CPM, chapitre 7 : ressources limitées. Données fictives.

duree  <- c(A=3, B=4, C=8, D=2, E=6, F=5, G=3, H=2, I=4, J=1)
besoin <- c(A=2, B=1, C=3, D=1, E=1, F=2, G=2, H=3, I=1, J=1)
avant  <- list(A="", B="A", C="B", D="A", E="D", F="B", G="F",
               H=c("C", "E"), I="B", J=c("G", "H"))
tard   <- c(A=0, B=3, C=7, D=7, E=9, F=9, G=14, H=15, I=14, J=17)
placer <- function(liste, K) {
  libre <- rep(K, 60); debut <- c()
  while (length(liste) > 0) {
    # la premiere tache de la liste dont les antecedents sont places
    ok <- sapply(liste, function(x)
      all(avant[[x]] %in% c("", names(debut))))
    x <- liste[ok][1]; liste <- setdiff(liste, x)
    p <- setdiff(avant[[x]], "")
    t <- max(0, debut[p] + duree[p])
    while (any(libre[t + 1:duree[x]] < besoin[x])) t <- t + 1
    debut[x] <- t
    semaines <- t + 1:duree[x]
    libre[semaines] <- libre[semaines] - besoin[x]
  }
  debut[order(names(debut))]
}
fin <- function(debut) max(debut + duree[names(debut)])
urgente <- names(sort(tard)); courte <- names(sort(duree))
for (K in 7:3)
  cat(K, "personnes : urgente", fin(placer(urgente, K)),
      " courte", fin(placer(courte, K)), "\n")
print(placer(urgente, 5))
