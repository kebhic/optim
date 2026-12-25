# OPTIM, Programmation linéaire : méthodes et sensibilité, chapitre 2 : polyèdres et sommets. Données fictives.

A <- cbind(x1 = c(1, 1, 1), x2 = c(2, 3, 3), x3 = c(1, 2, 1),
           e1 = c(1, 0, 0), e2 = c(0, 1, 0), e3 = c(0, 0, 1))
b <- c(40, 70, 80)
gain <- c(4, 9, 6, 0, 0, 0)
essai <- function(J) {
  if (abs(det(A[, J])) < 1e-9) return(NULL)   # colonnes liées
  x <- numeric(6)
  x[J] <- solve(A[, J], b)
  if (min(x) < -1e-9) return(NULL)            # valeur négative
  c(x, gain = sum(gain * x))
}
S <- do.call(rbind, combn(6, 3, essai, simplify = FALSE))
colnames(S)[1:6] <- colnames(A)
S[order(-S[, "gain"]), ]
