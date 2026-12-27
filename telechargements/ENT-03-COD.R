# OPTIM, Programmation en nombres entiers, chapitre 3 : séparation et évaluation. Données fictives.

ouvrir <- c(10, 8, 9, 12)
livrer <- matrix(c(3,  9, 5,  2,  2,  8,
                   4, 10, 8,  8,  8, 10,
                   2, 10, 6, 12,  3,  4,
                   8,  6, 2,  2, 11,  1), 4, byrow = TRUE)
# un cas : 1 = ouvert, 0 = ferme, NA = libre
limite <- function(cas) {
  part <- livrer + ifelse(is.na(cas), ouvrir / 6, 0)
  part[which(cas == 0), ] <- Inf
  y <- tabulate(apply(part, 2, which.min), 4) / 6
  y[!is.na(cas)] <- cas[!is.na(cas)]
  list(L = sum(apply(part, 2, min)) +
         sum(ouvrir[which(cas == 1)]), y = y)
}
nom <- function(cas) paste0("D", 1:4, ifelse(is.na(cas), "?",
         ifelse(cas == 1, "+", "-")), collapse = " ")
U <- 39; etape <- 0
chercher <- function(cas) {
  if (all(cas %in% 0)) return(invisible())   # impossible
  r <- limite(cas); etape <<- etape + 1
  libre <- r$y > 0 & r$y < 1
  if (ceiling(r$L - 1e-9) >= U) fin <- "arret"
  else if (!any(libre)) { U <<- r$L; fin <- "plan" }
  else fin <- paste0("couper sur D",
                     k <- which.max(ifelse(libre, r$y, 0)))
  cat(etape, nom(cas), format(round(r$L, 2), nsmall = 2),
      fin, "\n")
  if (startsWith(fin, "couper"))
    for (v in c(1, 0)) { cas[k] <- v; chercher(cas) }
}
chercher(rep(NA, 4))
cat("Minimum :", U, "\n")
