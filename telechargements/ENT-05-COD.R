# OPTIM, Programmation en nombres entiers, chapitre 5 : séparation et coupes. Données fictives.

library(lpSolve)
ouvrir <- c(10, 8, 9, 12)
livrer <- matrix(c(3,  9, 5,  2,  2,  8,
                   4, 10, 8,  8,  8, 10,
                   2, 10, 6, 12,  3,  4,
                   8,  6, 2,  2, 11,  1), 4, byrow = TRUE)
X <- function(i, j) 4 + 6 * (i - 1) + j    # place de x_ij
ligne <- function(k, v) replace(numeric(28), k, v)
base <- rbind(t(sapply(1:6, function(j) ligne(X(1:4, j), 1))),
              t(sapply(1:4, function(i)
                ligne(c(i, X(i, 1:6)), c(-6, rep(1, 6))))))
chercher <- function(tours, montrer = FALSE) {
  liens <- NULL; U <- 39; cas <- 0; calculs <- 0
  attente <- list(rep(NA, 4))        # NA : libre
  while (length(attente)) {
    e <- attente[[length(attente)]]
    attente[[length(attente)]] <- NULL
    cas <- cas + 1; t <- 0; L <- NULL; f <- which(!is.na(e))
    repeat {
      fixe <- t(sapply(f, ligne, v = 1))
      A <- rbind(base, liens, if (length(f)) fixe)
      s <- lp("min", c(ouvrir, t(livrer)), A,
              c(rep(">=", 6), rep("<=", 4 + NROW(liens)),
                rep("=", length(f))),
              c(rep(1, 6), rep(0, 4 + NROW(liens)), e[f]))
      calculs <- calculs + 1; L <- c(L, round(s$objval, 2))
      y <- s$solution[1:4]
      x <- matrix(s$solution[-(1:4)], 4, byrow = TRUE)
      viole <- which(x > y + 1e-6, arr.ind = TRUE)
      if (ceiling(s$objval - 1e-6) >= U || t == tours ||
          !nrow(viole)) break
      for (k in seq_len(nrow(viole))) {
        i <- viole[k, 1]             # on ajoute x_ij <= y_i
        liens <- rbind(liens, ligne(c(i, X(i, viole[k, 2])),
                                    c(-1, 1)))
      }
      t <- t + 1
    }
    libre <- y > 1e-6 & y < 1 - 1e-6
    if (montrer) cat("cas", cas, ":", L, "\n")
    if (ceiling(s$objval - 1e-6) >= U) next
    if (!any(libre)) { U <- round(s$objval); next }
    k <- which.max(ifelse(libre, round(y, 6), 0))
    for (v in 0:1) attente <- c(attente, list(replace(e, k, v)))
  }
  cat("tours :", tours, " minimum :", U, " cas :", cas,
      " calculs :", calculs, "\n")
}
chercher(1, montrer = TRUE)
for (tours in c(0, 2, 3)) chercher(tours)
