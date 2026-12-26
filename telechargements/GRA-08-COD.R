# OPTIM, Graphes, flots et réseaux, chapitre 8 : couplages. Données fictives.

accords <- matrix(c(1, 1, 0, 0, 0,
                    1, 0, 0, 1, 1,
                    0, 0, 1, 0, 0,
                    0, 0, 1, 1, 0,
                    0, 0, 1, 1, 0), 5, byrow = TRUE,
  dimnames = list(LETTERS[1:5], paste0("S", 1:5)))
place <- c(A = 1, B = 5, C = 3, D = 4)       # E sans stage
cases <- cbind(match(names(place), LETTERS), place)
cat("Accords respectes :", all(accords[cases] == 1), "\n")
cat("Un seul etudiant par stage :",
    !any(duplicated(place)), "\n")
touche_e <- c("A", "B"); touche_s <- c("S3", "S4")
reste <- accords
reste[touche_e, ] <- 0                 # on efface
reste[, touche_s] <- 0
cat("Accords non touches :", sum(reste), "\n")
cat("Places :", length(place), "\n")
cat("Sommets choisis :",
    length(touche_e) + length(touche_s), "\n")
