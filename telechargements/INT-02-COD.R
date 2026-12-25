# OPTIM, Introduction à la recherche opérationnelle, chapitre 2 : la démarche de la recherche opérationnelle. Données fictives.

jours <- data.frame(x = c(10, 30, 20, 30), y = c(9, 4, 6, 2),
                    minutes = c(782, 731, 716, 591))
modele <- lm(minutes ~ 0 + x + y, data = jours)
round(coef(modele), 2)
nouveaux <- data.frame(x = c(25, 16), y = c(5, 8))
data.frame(nouveaux, observe = c(729, 795),
           prevu = round(predict(modele, nouveaux)))
