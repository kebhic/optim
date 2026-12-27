# OPTIM, Programmation en nombres entiers, chapitre 4 : plans coupants. Données fictives.

# x + 3y + s = 8 (bois), 2x + 4y + t = 11 (heures)
# x + 2y + v = 5 (premiere coupe)
A <- rbind(bois   = c(x = 1, y = 3, s = 1, t = 0, v = 0),
           heures = c(    2,     4,     0,     1,     0),
           coupe  = c(    1,     2,     0,     0,     1))
b <- c(8, 11, 5); gain <- c(2, 5)
part <- function(a) round(a - floor(a + 1e-9), 9)
gomory <- function(lignes, base, ligne) {
  A <- A[lignes, ]; b <- b[lignes]
  hors <- setdiff(c("x", "y", "s", "t", "v")[1:(2 + length(b))],
                  base)
  B <- solve(A[, base])               # inverse de la base
  a <- (B %*% A[, hors])[ligne, ]; d <- (B %*% b)[ligne, ]
  cat("ligne :", ligne, "+", paste(round(a, 2), names(a),
      collapse = " + "), "=", d, "\n")
  cat("coupe :", paste(part(a), names(a), collapse = " + "),
      ">=", part(d), "\n")
}
gomory(1:2, c("x", "y"), "y")         # solution (0,5 ; 2,5)
gomory(1:3, c("y", "s", "t"), "y")    # solution (0 ; 2,5)
# tous les plans entiers : verifie-t-on les deux coupes ?
P <- expand.grid(x = 0:5, y = 0:2)
P <- P[P$x + 3 * P$y <= 8 & 2 * P$x + 4 * P$y <= 11, ]
cat(nrow(P), "plans, coupes vraies :",
    all(P$x + 2 * P$y <= 5 & P$y <= 2), "\n")
P$gain <- 2 * P$x + 5 * P$y
print(P[which.max(P$gain), ], row.names = FALSE)
