# OPTIM, Programmation linéaire : méthodes et sensibilité, chapitre 8 : programmation paramétrique. Données fictives.

# b change : b0 + t * d. On part d'une base bonne pour t = debut.
balayage <- function(A, b0, d, gain, base, debut) {
  m <- nrow(A); n <- ncol(A)
  Tout <- cbind(A, diag(m)); g <- c(gain, rep(0, m))
  noms <- c(paste0("x", 1:n), paste0("e", 1:m))
  t <- debut
  repeat {
    Inv <- solve(Tout[, base])
    p <- drop(Inv %*% b0); q <- drop(Inv %*% d)     # plan p + t q
    prix <- drop(g[base] %*% Inv)
    t2 <- ifelse(q < -1e-9, -p / q, Inf)
    s <- which.min(t2)
    cat("de", t, "a", t2[s], ": base", noms[base],
        "| gain", sum(prix * b0), "+", sum(prix * d), "t\n")
    if (t2[s] == Inf) break                         # plus de limite
    ligne <- drop(Inv[s, ] %*% Tout)                # simplexe dual
    net <- g - drop(prix %*% Tout)
    ligne[base] <- 0
    if (all(ligne > -1e-9)) { cat("ensuite, aucun plan\n"); break }
    k <- which.min(ifelse(ligne < -1e-9, net / ligne, Inf))
    base[s] <- k; t <- t2[s]
  }
}
A <- rbind(c(1, 2, 1), c(1, 3, 2), c(1, 3, 1))
gain <- c(4, 9, 6)
cat("tomates\n")
balayage(A, c(0, 70, 80), c(1, 0, 0), gain, c(3, 5, 6), 0)
cat("une tonne de plus, une heure de moins\n")
balayage(A, c(40, 70, 80), c(1, -1, 0), gain, c(1, 3, 6), 0)
