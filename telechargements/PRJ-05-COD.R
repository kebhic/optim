# OPTIM, Gestion de projet : PERT et CPM, chapitre 5 : accélérer un projet. Données fictives.

duree <- c(A=3, B=4, C=8, D=2, E=6, F=5, G=3, H=2, I=4, J=1)
gain  <- c(A=1, B=0, C=3, D=1, E=2, F=2, G=1, H=1, I=1, J=0)
prix  <- c(A=50, B=0, C=30, D=5, E=8, F=20, G=15, H=40, I=10, J=0)
chemins <- strsplit(c("ABCHJ", "ABFGJ", "ADEHJ", "ABI"), "")
fin <- function(d) max(sapply(chemins, function(k) sum(d[k])))
total <- 0
repeat {
  x <- names(gain)[gain > 0]            # encore accelerables
  s <- expand.grid(rep(list(0:1), length(x)))
  s <- as.matrix(s[order(as.matrix(s) %*% prix[x]), ])
  avant <- fin(duree); trouve <- FALSE
  for (i in seq_len(nrow(s))) {         # du moins cher au plus cher
    d <- duree; d[x] <- d[x] - s[i, ]
    if (fin(d) < avant) { trouve <- TRUE; break }
  }
  if (!trouve) break
  y <- x[s[i, ] == 1]; total <- total + sum(prix[y])
  gain[y] <- gain[y] - 1; duree <- d
  nom <- format(paste(y, collapse = " et "), width = 7)
  cat(fin(d), "semaines :", nom, "prix", sum(prix[y]),
      " total", total, "\n")
}
