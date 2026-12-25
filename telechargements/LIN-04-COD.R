# OPTIM, Programmation linéaire : méthodes et sensibilité, chapitre 4 : deux phases et grand M. Données fictives.

simplexe <- function(Tab, base, ligne, permis) {
  m <- length(base); fin <- ncol(Tab)
  repeat {
    net <- Tab[ligne, permis]
    if (max(net) <= 1e-9) break                   # fini
    k <- permis[which.max(net)]                   # entre
    d <- Tab[1:m, k]
    q <- ifelse(d > 1e-9, Tab[1:m, fin] / d, Inf)
    if (min(q) == Inf) stop("gain sans limite")
    s <- which.min(q)                             # sort
    cat("entre", colnames(Tab)[k])
    cat("  sort", colnames(Tab)[base[s]])
    Tab[s, ] <- Tab[s, ] / Tab[s, k]              # pivot
    for (i in setdiff(1:nrow(Tab), s))
      Tab[i, ] <- Tab[i, ] - Tab[i, k] * Tab[s, ]
    base[s] <- k
    cat("  manque", Tab[m + 1, fin])
    cat("  gain", -Tab[m + 2, fin], "\n")
  }
  list(Tab = Tab, base = base)
}
deux_phases <- function(A, b, C, d, gain) {     # A x <= b, C x >= d
  m <- nrow(A); p <- nrow(C); n <- ncol(A); Z <- matrix(0, m, p)
  Tab <- rbind(cbind(A, diag(m), Z, Z, b),
               cbind(C, t(Z), -diag(p), diag(p), d))
  manque <- colSums(Tab[m + 1:p, , drop = FALSE])
  manque[n + m + p + 1:p] <- 0
  Tab <- rbind(Tab, manque, c(gain, rep(0, m + 2 * p + 1)))
  colnames(Tab) <- c(paste0("x", 1:n), paste0("e", 1:m),
                     paste0("s", 1:p), paste0("a", 1:p), "")
  vrais <- 1:(n + m + p)
  cat("Phase 1\n")
  R <- simplexe(Tab, c(n + 1:m, n + m + p + 1:p), m + p + 1, vrais)
  reste <- R$Tab[m + p + 1, ncol(Tab)]
  if (reste > 1e-9)
    return(cat("aucun plan, il manque", reste, "\n"))
  cat("Phase 2\n")
  R <- simplexe(R$Tab, R$base, m + p + 2, vrais)
  setNames(R$Tab[1:(m + p), ncol(Tab)], colnames(Tab)[R$base])
}
A <- rbind(c(1, 2, 1), c(1, 3, 2), c(1, 3, 1)); b <- c(40, 70, 80)
C <- rbind(c(0, 1, 0), c(1, 1, 0))
deux_phases(A, b, C, c(5, 15), c(4, 9, 6))
deux_phases(A, b, C[1, , drop = FALSE], 25, c(4, 9, 6))
