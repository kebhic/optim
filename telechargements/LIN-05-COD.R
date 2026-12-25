# OPTIM, Programmation linéaire : méthodes et sensibilité, chapitre 5 : le simplexe révisé. Données fictives.

revise <- function(A, b, gain) {
  m <- nrow(A); n <- ncol(A)
  Tout <- cbind(A, diag(m)); g <- c(gain, rep(0, m))
  noms <- c(paste0("x", 1:n), paste0("e", 1:m))
  base <- n + 1:m; Inv <- diag(m)
  repeat {
    plan <- drop(Inv %*% b)
    prix <- drop(g[base] %*% Inv)
    net <- g - drop(prix %*% Tout)
    cat("prix", prix, "| gain", sum(prix * b), "\n")
    if (max(net) <= 1e-9) break                  # fini
    k <- which.max(net)                          # entre
    d <- drop(Inv %*% Tout[, k])
    s <- which.min(ifelse(d > 1e-9, plan / d, Inf))
    if (d[s] <= 1e-9) stop("gain sans limite")
    cat("entre", noms[k], " sort", noms[base[s]], "\n")
    Inv[s, ] <- Inv[s, ] / d[s]                  # mise à jour
    for (i in setdiff(1:m, s))
      Inv[i, ] <- Inv[i, ] - d[i] * Inv[s, ]
    base[s] <- k
  }
  dimnames(Inv) <- list(noms[base], NULL)
  list(plan = setNames(plan, noms[base]), inverse = Inv)
}
A <- rbind(c(1, 2, 1), c(1, 3, 2), c(1, 3, 1))
revise(A, c(40, 70, 80), c(4, 9, 6))
