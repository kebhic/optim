# OPTIM, Introduction à la recherche opérationnelle, chapitre 5 : hasard ou certitude. Données fictives.

set.seed(5)
demande <- sample(c(2, 6, 10), 10000, replace = TRUE)
gain <- function(x, y) 300 * x + 800 * pmin(y, demande)
for (n in c(10, 100, 10000))
  cat(n, "jours :", round(mean(gain(28, 6)[1:n])), "et",
      round(mean(gain(36, 2)[1:n])), "\n")
