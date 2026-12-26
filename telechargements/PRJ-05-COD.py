# OPTIM, Gestion de projet : PERT et CPM, chapitre 5 : accélérer un projet. Données fictives.

from itertools import product
def meilleur(duree, gain, prix, chemins):
    """Moindre prix pour chaque durée, en essayant tous les choix."""
    prix_min = {}
    for y in product(*[range(gain[x] + 1) for x in duree]):
        y = dict(zip(duree, y))
        fin = max(sum(duree[x] - y[x] for x in c) for c in chemins)
        cout = sum(prix[x] * y[x] for x in duree)
        if cout < prix_min.get(fin, (float("inf"),))[0]:
            choix = [f"{x}-{k}" for x, k in y.items() if k]
            prix_min[fin] = cout, choix
    return sorted(prix_min.items(), reverse=True)
print("La crèche")
T = "ABCDEFGHIJ"
for fin, (cout, choix) in meilleur(
        dict(zip(T, (3, 4, 8, 2, 6, 5, 3, 2, 4, 1))),
        dict(zip(T, (1, 0, 3, 1, 2, 2, 1, 1, 1, 0))),
        dict(zip(T, (50, 0, 30, 5, 8, 20, 15, 40, 10, 0))),
        ["ABCHJ", "ABFGJ", "ADEHJ", "ABI"]):
    print(fin, "semaines, prix", cout, *choix)
print("Le petit exemple")
T = "PQMRS"
for fin, (cout, choix) in meilleur(
        dict(zip(T, (3, 6, 4, 6, 3))), dict(zip(T, (1, 0, 3, 0, 1))),
        dict(zip(T, (20, 0, 10, 0, 20))), ["PR", "PMS", "QS"]):
    print(fin, "jours, prix", cout, *choix)
