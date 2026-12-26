# OPTIM, Gestion de projet : PERT et CPM, chapitre 1 : décrire un projet par un réseau. Données fictives.

from functools import lru_cache
creche = dict(A="", B="A", C="B", D="A", E="D",
              F="B", G="F", H="CE", I="B", J="GH")
def trouver(avant):
    """Un ordre possible, ou un cercle."""
    ordre = []
    while len(ordre) < len(avant):
        libres = [t for t in avant if t not in ordre
                  and all(p in ordre for p in avant[t])]
        if not libres:
            return cercle(avant, ordre)
        ordre.append(libres[0])
    return "ordre  " + " ".join(ordre)
def cercle(avant, faites):
    """Remonte de tâche bloquée en tâche bloquée."""
    vues = [next(t for t in avant if t not in faites)]
    while True:
        p = next(q for q in avant[vues[-1]] if q not in faites)
        if p in vues:
            return "cercle " + " ".join(vues[vues.index(p):][::-1])
        vues.append(p)
@lru_cache(None)
def compter(faites=frozenset()):
    """Le nombre d'ordres possibles pour finir la crèche."""
    if len(faites) == len(creche):
        return 1
    return sum(compter(faites | {t}) for t in creche
               if t not in faites and set(creche[t]) <= faites)
print(trouver(creche))
print(trouver({**creche, "F": "BJ"}))
print("ordres possibles :", compter())
