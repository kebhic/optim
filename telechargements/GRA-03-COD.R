# OPTIM, Graphes, flots et réseaux, chapitre 3 : plus courts chemins. Données fictives.

km <- c(RA=9, RB=6, AC=1, BC=3, AD=8, BE=3, CD=5, CE=7,
        DH=2, EH=9)
lieux <- c("R","A","B","C","D","E","H")
trajet <- function(km, depart, arrivee) {   # Dijkstra
  a <- substr(names(km), 1, 1); b <- substr(names(km), 2, 2)
  d <- setNames(rep(Inf, 7), lieux); d[depart] <- 0
  avant <- setNames(rep("", 7), lieux)
  libres <- lieux
  while (length(libres) > 0) {
    x <- libres[which.min(d[libres])]       # le plus proche
    libres <- setdiff(libres, x)            # on le fixe
    for (k in which(a == x | b == x)) {     # ses voisins
      y <- if (a[k] == x) b[k] else a[k]
      if (d[x] + km[k] < d[y]) {
        d[y] <- d[x] + km[k]; avant[y] <- x
      }
    }
  }
  t <- arrivee                              # on remonte
  while (t[1] != depart) t <- c(avant[t[1]], t)
  list(d = d, t = paste(t, collapse = " "))
}
r <- trajet(km, "R", "H")
print(r$d)
cat("Trajet :", r$t, "\n")
for (f in names(km)) {                      # une route fermee
  s <- trajet(km[names(km) != f], "R", "H")
  if (s$d["H"] > 16)
    cat("Sans", f, ":", s$d["H"], "km,", s$t, "\n")
}
