# OPTIM, Programmation en nombres entiers, chapitre 10 : programmes mixtes non linéaires. Données fictives.

fixe <- c(A = 160, B = 280, C = 80); b <- c(5, 7, 7)
q <- c(0.1, 0.2, 0.1); maxi <- c(40, 60, 60); besoin <- 60
# puissance de chaque centrale quand un megawatt de plus vaut prix
puissance <- function(prix, S)
  pmin(maxi[S], pmax(0, (prix - b[S]) / (2 * q[S])))
# on cherche le prix qui donne la puissance voulue
repartir <- function(S) {
  if (sum(maxi[S]) < besoin) return(NULL)
  bas <- 0; haut <- 100
  for (k in 1:60) {
    m <- (bas + haut) / 2
    if (sum(puissance(m, S)) < besoin) bas <- m else haut <- m
  }
  p <- puissance(haut, S)
  list(p = p, cout = sum(fixe[S] + b[S] * p + q[S] * p^2))
}
for (n in 1:7) {               # les 7 choix de centrales
  S <- which(bitwAnd(n, c(1, 2, 4)) > 0)
  r <- repartir(S)
  nom <- paste(names(fixe)[S], collapse = " ")
  if (is.null(r)) cat(nom, ": pas assez de puissance\n") else
    cat(nom, ": puissances", round(r$p, 2),
        " cout", round(r$cout, 2), "\n")
}
# la limite donnee par un prix : prix * besoin - gains positifs
limite <- function(prix) {
  p <- puissance(prix, 1:3)
  gain <- prix * p - (fixe + b * p + q * p^2)
  prix * besoin - sum(pmax(0, gain))
}
for (prix in 12:14) cat("prix", prix, ": limite", limite(prix), "\n")
