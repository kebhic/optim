# OPTIM, Gestion des stocks, chapitre 5 : classer les articles, ABC et XYZ. Données fictives.

v <- c(ciment = 1800, fer = 900, carrelage = 360, peinture = 225,
       briques = 100, robinets = 64, clous = 36, colle = 16,
       pinceaux = 9, joints = 4) * 1000
part <- cumsum(v) / sum(v)
avant <- c(0, part[-length(v)])
classe <- cut(avant, c(-1, 0.80, 0.95, 1), labels = c("A", "B", "C"))
data.frame(part = round(100 * part, 1), classe)

carrelage <- c(0, 0, 80, 0, 10, 0, 0, 90, 0, 0, 70, 0)
cv <- function(x) sqrt(mean((x - mean(x))^2)) / mean(x)
round(100 * cv(carrelage))
