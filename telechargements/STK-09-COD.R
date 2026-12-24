# OPTIM, Gestion des stocks, chapitre 9 : plusieurs produits sous contrainte. Données fictives.

K <- c(5000, 4000, 5000); D <- c(1200, 250, 160)
h <- c(300, 200, 160);    w <- c(0.10, 0.04, 0.16)
Q <- function(l) sqrt(2 * K * D / (h + 2 * l * w))
place <- function(l) sum(w * Q(l))
cout <- function(q) sum(K * D / q + h * q / 2)
l <- uniroot(function(l) place(l) - 30, c(0, 1e5), tol = 1e-9)$root
round(l, 1)
round(Q(l), 1)
round(c(ideal = cout(Q(0)), optimum = cout(Q(l)),
        reduction = cout(0.75 * Q(0))))
