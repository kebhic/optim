# OPTIM, Gestion des stocks, chapitre 10 : le juste-à-temps. Données fictives.

D <- 1200; h <- 300; K0 <- 5000; beta <- 6000
total <- function(K) sqrt(2 * K * D * h) + beta * log(K0 / K)
o <- optimize(total, c(1, K0), tol = 1e-6)
round(c(K = o$minimum, lot = sqrt(2 * o$minimum * D / h),
        cout = o$objective))
K <- c(5000, 1250, 200, 50)
data.frame(K, lot = sqrt(2 * K * D / h), total = round(total(K)))
