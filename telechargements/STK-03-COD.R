# OPTIM, Gestion des stocks, chapitre 3 : remises, ruptures, livraison progressive. Données fictives.

D <- 1200; K <- 5000; h <- 300
prog <- function(Q, P = 1600) D / Q * K + h * (1 - D / P) * Q / 2
o <- optimize(prog, c(1, 1200), tol = 1e-8)
round(c(Q = o$minimum, cout = o$objective))

att <- function(x, b = 240)
  (D * K + h * x[2]^2 / 2 + b * (x[1] - x[2])^2 / 2) / x[1]
o <- optim(c(200, 100), att, control = list(reltol = 1e-14))
round(c(Q = o$par[1], S = o$par[2], cout = o$value))
