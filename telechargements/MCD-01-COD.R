# OPTIM, Aide multicritère à la décision, chapitre 1 : poser un problème multicritère. Données fictives.

sites <- data.frame(cout = c(55, 60, 70, 70, 30),
                    trajet = c(20, 22, 30, 10, 22),
                    etals = c(110, 130, 90, 100, 90),
                    calme = c(4, 6, 7, 8, 4),
                    row.names = c("A", "B", "C", "D", "E"))
sens <- c(-1, -1, 1, 1)           # -1 : a diminuer, 1 : a augmenter
Y <- t(t(as.matrix(sites)) * sens)    # tout est a augmenter
domine <- function(a, b) all(a >= b) && any(a > b)
for (i in 1:5) for (j in 1:5)
  if (domine(Y[i, ], Y[j, ]))
    cat(rownames(Y)[i], "domine", rownames(Y)[j], "\n")
# appliquer des seuils, l'un apres l'autre
garder <- function(ok, texte) {
  sites <<- sites[ok, ]
  cat(texte, ":", rownames(sites), "\n")
}
garder(sites$cout <= 65, "cout de 65 au plus")
garder(sites$etals >= 100, "100 etals au moins")
garder(sites$calme >= 5, "calme de 5 au moins")
