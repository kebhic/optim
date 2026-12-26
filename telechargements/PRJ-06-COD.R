# OPTIM, Gestion de projet : PERT et CPM, chapitre 6 : arbitrer entre temps et coût. Données fictives.

# moindre prix d'acceleration, trouve au chapitre 5
duree <- 18:13
prix  <- c(0, 30, 60, 105, 155, 215)
cout <- function(h) h * duree + prix
print(data.frame(duree, prix, semaines = 48 * duree,
                 total = cout(48)), row.names = FALSE)
cat("prix de chaque semaine :", diff(prix), "\n")
for (h in c(20, 35, 48, 55, 70)) {
  k <- which.min(cout(h))
  cat("cout par semaine", h, ": finir en", duree[k],
      "semaines, total", cout(h)[k], "\n")
}
