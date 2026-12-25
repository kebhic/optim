# OPTIM, Programmation linéaire : méthodes et sensibilité, chapitre 3 : l'algorithme du simplexe. Données fictives.

simplexe <- function(A, b, gain) {
  m <- nrow(A); n <- ncol(A)
  noms <- c(paste0("x", 1:n), paste0("e", 1:m))
  Tab <- rbind(cbind(A, diag(m), b), c(gain, rep(0, m + 1)))
  base <- n + 1:m
  repeat {
    net <- Tab[m + 1, 1:(n + m)]
    if (max(net) <= 1e-9) break                   # fini
    k <- which.max(net)                           # entre
    d <- Tab[1:m, k]
    q <- ifelse(d > 1e-9, Tab[1:m, n + m + 1] / d, Inf)
    if (min(q) == Inf) stop("gain sans limite")
    s <- which.min(q)                             # sort
    cat("entre", noms[k], " sort", noms[base[s]])
    Tab[s, ] <- Tab[s, ] / Tab[s, k]              # pivot
    for (i in setdiff(1:(m + 1), s))
      Tab[i, ] <- Tab[i, ] - Tab[i, k] * Tab[s, ]
    base[s] <- k
    cat("  gain", -Tab[m + 1, n + m + 1], "\n")
  }
  list(plan = setNames(Tab[1:m, n + m + 1], noms[base]),
       prix = unname(-Tab[m + 1, n + 1:m]))
}
A <- rbind(c(1, 2, 1), c(1, 3, 2), c(1, 3, 1))
simplexe(A, c(40, 70, 80), c(4, 9, 6))
