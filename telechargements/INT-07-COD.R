# OPTIM, Introduction à la recherche opérationnelle, chapitre 7 : hypothèses et limites d'un modèle. Données fictives.

p <- expand.grid(x = 0:40, y = 0:12)
p <- subset(p, x + 2 * y <= 40 & 3 * x + 14 * y <= 168)
p$modele <- 300 * p$x + 800 * p$y
yaourt <- 300 * pmin(p$x, 20) + 150 * pmax(p$x - 20, 0)
p$reel <- yaourt + 800 * p$y
p[which.max(p$modele), ]
p[which.max(p$reel), ]
max(abs(p$modele - p$reel))
