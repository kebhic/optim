# OPTIM, Graphes, flots et réseaux, chapitre 2 : arbre couvrant minimal. Données fictives.

km <- c(RA=9, RB=6, AC=1, BC=3, AD=8, BE=3, CD=5, CE=7,
        DH=2, EH=9)
arbre <- function(km) {                # la regle de Kruskal
  lieux <- unique(unlist(strsplit(names(km), "")))
  morceau <- setNames(seq_along(lieux), lieux)
  prises <- c()
  for (r in names(sort(km))) {  # la plus courte d'abord
    x <- substr(r, 1, 1); y <- substr(r, 2, 2)
    if (morceau[x] != morceau[y]) {    # deux morceaux : on prend
      morceau[morceau == morceau[y]] <- morceau[x]
      prises <- c(prises, r)
    }                                  # sinon : cycle, on refuse
  }
  prises
}
choix <- arbre(km)
cat("Routes choisies :", choix, "\n")
cat("Total :", sum(km[choix]), "km\n")
for (r in choix) {              # une route devient inutilisable
  reste <- km[names(km) != r]
  N <- arbre(reste)
  cat("Sans", r, ": on prend", setdiff(N, choix),
      "et le total devient", sum(reste[N]), "km\n")
}
