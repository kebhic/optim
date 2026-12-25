# OPTIM, Introduction à la recherche opérationnelle, chapitre 6 : le temps et les quantités entières. Données fictives.

plans <- expand.grid(x = 0:6, y = 0:4)
plans <- subset(plans, x + y <= 6 & 5 * x + 9 * y <= 36)
plans$gain <- 4 * plans$x + 7 * plans$y
nrow(plans)
head(plans[order(-plans$gain), ], 3)
