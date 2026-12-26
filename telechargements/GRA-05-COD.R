# OPTIM, Graphes, flots et réseaux, chapitre 5 : flot à coût minimal. Données fictives.

prix <- c(RA=9, RB=6, AC=1, BC=3, AD=8, BE=3, CD=5, CE=7,
          DH=2, EH=9)                  # dinars par m3
cap  <- c(RA=5, RB=9, AC=7, BC=3, AD=3, BE=6, CD=5, CE=4,
          DH=9, EH=6)
flot <- c(RA=2, RB=8, AC=2, BC=3, AD=0, BE=5, CD=5, CE=0,
          DH=5, EH=5)
cat("Cout du flot :", sum(prix * flot), "dinars\n")
p <- c(R=0, B=6, A=9, E=9, C=10, D=16, H=18)  # prix de l'eau
a <- substr(names(prix), 1, 1); b <- substr(names(prix), 2, 2)
ecart <- p[b] - p[a]                   # ce que l'eau gagne
etat <- ifelse(flot == 0, "vide",
               ifelse(flot == cap, "plein", "ouvert"))
print(data.frame(prix, ecart = unname(ecart), etat))
bon <- (etat == "vide" & ecart <= prix) |
       (etat == "plein" & ecart >= prix) |
       (etat == "ouvert" & ecart == prix)
cat("Controle des dix tuyaux :", all(bon), "\n")
