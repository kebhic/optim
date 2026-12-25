# OPTIM, Introduction à la recherche opérationnelle, chapitre 1 : décider sous contraintes. Données fictives.

A <- rbind(lait = c(1, 2), travail = c(1, 4))   # par caisse
gain <- c(yaourt = 300, fromage = 800)
dispo <- c(lait = 40, travail = 56)
plan <- solve(A, dispo)
prix <- solve(t(A), gain)
plan; prix
c(gain_du_plan = sum(gain * plan),
  valeur_des_ressources = sum(prix * dispo))
