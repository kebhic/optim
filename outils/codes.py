"""Extrait les codes R et Python d'un chapitre.   python outils/codes.py"""
import re
from registre import *
CH = [("STK", "chapitres/01-pourquoi-un-stock.qmd", "STK-01-COD", "chapitre 1 : pourquoi garder un stock"),
      ("STK", "chapitres/02-quantite-economique.qmd", "STK-02-COD", "chapitre 2 : la quantité économique de commande"),
      ("STK", "chapitres/03-remises-ruptures-livraison.qmd", "STK-03-COD", "chapitre 3 : remises, ruptures, livraison progressive"),
      ("STK", "chapitres/04-point-de-commande.qmd", "STK-04-COD", "chapitre 4 : le point de commande"),
      ("STK", "chapitres/05-classer-les-articles.qmd", "STK-05-COD", "chapitre 5 : classer les articles, ABC et XYZ"),
      ("STK", "chapitres/06-stock-de-securite.qmd", "STK-06-COD", "chapitre 6 : le stock de sécurité"),
      ("STK", "chapitres/07-vendeur-de-journaux.qmd", "STK-07-COD", "chapitre 7 : le vendeur de journaux"),
      ("STK", "chapitres/08-suivi-continu-periodique.qmd", "STK-08-COD", "chapitre 8 : suivi continu, suivi périodique"),
      ("STK", "chapitres/09-plusieurs-produits.qmd", "STK-09-COD", "chapitre 9 : plusieurs produits sous contrainte"),
      ("STK", "chapitres/10-juste-a-temps.qmd", "STK-10-COD", "chapitre 10 : le juste-à-temps"),
      ("INT", "chapitres/01-decider-sous-contraintes.qmd", "INT-01-COD", "chapitre 1 : décider sous contraintes"),
      ("INT", "chapitres/02-demarche.qmd", "INT-02-COD", "chapitre 2 : la démarche de la recherche opérationnelle"),
      ("INT", "chapitres/03-variables-objectif-contraintes.qmd", "INT-03-COD", "chapitre 3 : variables, objectif, contraintes"),
      ("INT", "chapitres/04-methode-graphique.qmd", "INT-04-COD", "chapitre 4 : le domaine réalisable et la méthode graphique"),
      ("INT", "chapitres/05-hasard-ou-certitude.qmd", "INT-05-COD", "chapitre 5 : hasard ou certitude"),
      ("INT", "chapitres/06-temps-et-entiers.qmd", "INT-06-COD", "chapitre 6 : le temps et les quantités entières"),
      ("INT", "chapitres/07-hypotheses-et-limites.qmd", "INT-07-COD", "chapitre 7 : hypothèses et limites d'un modèle"),
      ("INT", "chapitres/08-projet-complet.qmd", "INT-08-COD", "chapitre 8 : un projet complet"),
      ("LIN", "chapitres/01-formuler.qmd", "LIN-01-COD", "chapitre 1 : formuler un programme linéaire"),
      ("LIN", "chapitres/02-polyedres-et-sommets.qmd", "LIN-02-COD", "chapitre 2 : polyèdres et sommets"),
      ("LIN", "chapitres/03-simplexe.qmd", "LIN-03-COD", "chapitre 3 : l'algorithme du simplexe"),
      ("LIN", "chapitres/04-deux-phases.qmd", "LIN-04-COD", "chapitre 4 : deux phases et grand M"),
      ("LIN", "chapitres/05-simplexe-revise.qmd", "LIN-05-COD", "chapitre 5 : le simplexe révisé"),
      ("LIN", "chapitres/06-dualite.qmd", "LIN-06-COD", "chapitre 6 : dualité et prix fictifs"),
      ("LIN", "chapitres/07-sensibilite.qmd", "LIN-07-COD", "chapitre 7 : analyse de sensibilité"),
      ("LIN", "chapitres/08-parametrique.qmd", "LIN-08-COD", "chapitre 8 : programmation paramétrique"),
      ("LIN", "chapitres/09-etudes-de-cas.qmd", "LIN-09-COD", "chapitre 9 : études de cas"),
      ("PRJ", "chapitres/01-reseau.qmd", "PRJ-01-COD", "chapitre 1 : décrire un projet par un réseau"),
      ("PRJ", "chapitres/02-dates.qmd", "PRJ-02-COD", "chapitre 2 : calculer les dates"),
      ("PRJ", "chapitres/03-marges.qmd", "PRJ-03-COD", "chapitre 3 : marges et chemin critique"),
      ("PRJ", "chapitres/04-pert.qmd", "PRJ-04-COD", "chapitre 4 : PERT et durées incertaines"),
      ("PRJ", "chapitres/05-accelerer.qmd", "PRJ-05-COD", "chapitre 5 : accélérer un projet"),
      ("PRJ", "chapitres/06-temps-cout.qmd", "PRJ-06-COD", "chapitre 6 : arbitrer entre temps et coût"),
      ("PRJ", "chapitres/07-ressources.qmd", "PRJ-07-COD", "chapitre 7 : ressources limitées"),
      ("PRJ", "chapitres/08-projets.qmd", "PRJ-08-COD", "chapitre 8 : plusieurs projets"),
      ("PRJ", "chapitres/09-portefeuille.qmd", "PRJ-09-COD", "chapitre 9 : choisir un portefeuille de projets"),
      ("GRA", "chapitres/01-graphe.qmd", "GRA-01-COD", "chapitre 1 : modéliser par un graphe"),
      ("GRA", "chapitres/02-arbre.qmd", "GRA-02-COD", "chapitre 2 : arbre couvrant minimal"),
      ("GRA", "chapitres/03-chemins.qmd", "GRA-03-COD", "chapitre 3 : plus courts chemins"),
      ("GRA", "chapitres/04-flot.qmd", "GRA-04-COD", "chapitre 4 : flot maximal et coupe minimale"),
      ("GRA", "chapitres/05-cout.qmd", "GRA-05-COD", "chapitre 5 : flot à coût minimal"),
      ("GRA", "chapitres/06-transport.qmd", "GRA-06-COD", "chapitre 6 : le problème de transport"),
      ("GRA", "chapitres/07-affectation.qmd", "GRA-07-COD", "chapitre 7 : le problème d'affectation"),
      ("GRA", "chapitres/08-couplages.qmd", "GRA-08-COD", "chapitre 8 : couplages"),
      ("ENT", "chapitres/01-binaires.qmd", "ENT-01-COD", "chapitre 1 : modéliser avec des variables binaires"),
      ("ENT", "chapitres/02-relaxation.qmd", "ENT-02-COD", "chapitre 2 : relaxation et bornes"),
      ("ENT", "chapitres/03-separation.qmd", "ENT-03-COD", "chapitre 3 : séparation et évaluation"),
      ("ENT", "chapitres/04-coupes.qmd", "ENT-04-COD", "chapitre 4 : plans coupants"),
      ("ENT", "chapitres/05-separation-coupes.qmd", "ENT-05-COD", "chapitre 5 : séparation et coupes")]
def main():
    for v, src, nom, sujet in CH:
        t = (RACINE / "volumes" / v / src).read_text(encoding="utf8")
        for lang, x in (("r", "R"), ("python", "py")):
            b = re.findall(rf"```{lang}\n(.*?)```", t, re.S)
            (RACINE / "telechargements" / f"{nom}.{x}").write_text(f"# OPTIM, {V[v]['titre']}, {sujet}. Données fictives.\n\n" + "\n".join(b), encoding="utf8")
if __name__ == "__main__": main()
