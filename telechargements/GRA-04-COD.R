# OPTIM, Graphes, flots et réseaux, chapitre 4 : flot maximal et coupe minimale. Données fictives.

cap <- c(RA=5, RB=9, AC=7, BC=3, AD=3, BE=6, CD=5, CE=4,
         DH=9, EH=2)
flot <- c(RA=5, RB=5, AC=2, BC=3, AD=3, BE=2, CD=5, CE=0,
          DH=8, EH=2)                  # fait a la main
a <- substr(names(cap), 1, 1); b <- substr(names(cap), 2, 2)
cat("Capacites respectees :", all(flot >= 0 & flot <= cap), "\n")
for (x in c("A","B","C","D","E"))      # rien ne se perd
  cat(x, ": entre", sum(flot[b == x]), ", sort", sum(flot[a == x]),
      "\n")
cat("Arrive en H :", sum(flot[b == "H"]), "\n")
# toutes les coupes : R avec certains villages
villages <- c("A","B","C","D","E")
valeur <- c()
for (k in 0:31) {
  avec <- villages[bitwAnd(k, 2^(0:4)) > 0]
  S <- c("R", avec)
  nom <- paste(S, collapse = "")
  valeur[nom] <- sum(cap[a %in% S & !(b %in% S)])
}
cat("Nombre de coupes :", length(valeur), "\n")
print(sort(valeur)[1:5])
