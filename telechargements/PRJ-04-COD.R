# OPTIM, Gestion de projet : PERT et CPM, chapitre 4 : PERT et durées incertaines. Données fictives.

a <- c(A=2, B=3, C=7,  D=1, E=4,  F=3,  G=3, H=1, I=3, J=1)
m <- c(A=3, B=4, C=8,  D=2, E=6,  F=5,  G=3, H=2, I=4, J=1)
b <- c(A=4, B=8, C=12, D=3, E=11, F=10, G=3, H=3, I=5, J=1)
mu <- (a + 4 * m + b) / 6
v  <- ((b - a) / 6)^2
chemins <- c("ABCHJ", "ABFGJ", "ADEHJ", "ABI")
x <- strsplit(chemins, "")
moyenne <- sapply(x, function(k) sum(mu[k]))
ecart   <- sapply(x, function(k) sqrt(sum(v[k])))
names(moyenne) <- chemins
print(round(rbind(moyenne, ecart,
  p18 = pnorm(18, moyenne, ecart),
  p20 = pnorm(20, moyenne, ecart)), 3))
cat("date a 90 % :", round(qnorm(0.9, 19, ecart[1]), 1), "\n")
