# OPTIM, Programmation en nombres entiers, chapitre 7 : couvrir et partitionner. Données fictives.

cout <- c(2, 7, 3, 4, 3, 2)
sert <- list(2:4, c(3, 4, 6), c(1, 2, 5), 4:6, c(1, 3), 1:2)
# A[q, s] = 1 si le site s dessert le quartier q
A <- sapply(sert, function(s) as.integer(1:6 %in% s))
dimnames(A) <- list(paste0("Q", 1:6), paste0("S", 1:6))
print(A)
# les 64 choix possibles, une ligne par choix
X <- as.matrix(expand.grid(rep(list(0:1), 6)))
fois <- X %*% t(A)    # combien de fois chaque quartier
prix <- as.vector(X %*% cout)
moins_cher <- function(garde) {
  p <- min(prix[garde]); k <- which(garde & prix == p)
  cat("cout", p, ":", apply(X[k, , drop = FALSE], 1, function(x)
    paste0("S", which(x == 1), collapse = " ")), "\n")
}
cat("Couvrir      "); moins_cher(rowSums(fois >= 1) == 6)
cat("Partitionner "); moins_cher(rowSums(fois == 1) == 6)
# la regle gloutonne
reste <- 1:6; total <- 0
while (length(reste) > 0) {
  neufs <- colSums(A[reste, , drop = FALSE])
  s <- which.min(cout / neufs)
  cat("On ouvre", colnames(A)[s],
      "- nouveaux quartiers :", neufs[s],
      "- cout de chacun :", round(cout[s] / neufs[s], 2), "\n")
  total <- total + cout[s]; reste <- setdiff(reste, sert[[s]])
}
cat("Cout de la regle :", total, "\n")
