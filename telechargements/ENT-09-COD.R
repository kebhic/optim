# OPTIM, Programmation en nombres entiers, chapitre 9 : programmes mixtes linéaires. Données fictives.

vente <- c(40, 50, 40, 60, 40); n <- length(vente)
lancer <- 120; garder <- 2
# un lot fabrique en semaine a pour les semaines a a b
lot <- function(a, b) {
  t <- a:b
  lancer + sum(garder * (t - a) * vente[t])
}
# G[t + 1] : meilleur cout pour les t premieres semaines
G <- c(0, rep(NA, n)); debut <- rep(NA, n)
for (b in 1:n) {
  essai <- sapply(1:b, function(a) G[a] + lot(a, b))
  G[b + 1] <- min(essai); debut[b] <- which.min(essai)
  cat("semaine", b, ": essais", essai, " meilleur", G[b + 1], "\n")
}
# on relit les lots, du dernier au premier
b <- n
while (b > 0) {
  a <- debut[b]
  cat("lot en semaine", a, ": quantite", sum(vente[a:b]), "\n")
  b <- a - 1
}
cat("prix des semaines :", diff(G), "\n")
