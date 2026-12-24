# OPTIM, Gestion des stocks, chapitre 2 : la quantité économique de commande. Données fictives.

D <- 1200; K <- 5000; h <- 300
C <- function(Q) D / Q * K + Q / 2 * h
c(formule = sqrt(2 * K * D / h),
  recherche = optimize(C, c(1, 1200), tol = 1e-6)$minimum)

Q <- c(50, 100, 150, 200, 300, 400, 1200)
data.frame(Q, commandes = D / Q * K,
           garde = Q / 2 * h, total = C(Q))
