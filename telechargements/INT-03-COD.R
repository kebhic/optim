# OPTIM, Introduction à la recherche opérationnelle, chapitre 3 : variables, objectif, contraintes. Données fictives.

library(lpSolve)   # install.packages("lpSolve") la première fois
cout <- rbind(nord = c(4, 6, 9), sud = c(5, 3, 4))
s <- lp.transport(cout, "min", rep("<=", 2), c(30, 20),
                  rep("=", 3), c(15, 20, 15))
s$solution
s$objval
