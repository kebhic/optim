# OPTIM, Graphes, flots et réseaux, chapitre 7 : le problème d'affectation. Données fictives.

from itertools import permutations
heures = [[7, 3, 5, 4], [2, 7, 3, 5],
          [2, 3, 5, 8], [9, 7, 3, 6]]
def hongroise(c, detail=False):
    n = len(c)
    u = [min(ligne) for ligne in c]          # par ligne
    v = [min(c[i][j] - u[i] for i in range(n))
         for j in range(n)]                  # par colonne
    qui = {}                 # colonne -> ligne choisie
    def ecart(i, j):
        return c[i][j] - u[i] - v[j]
    def placer(i, vues):     # chercher un zéro pour i
        for j in range(n):
            if ecart(i, j) == 0 and j not in vues:
                vues.add(j)
                if j not in qui or placer(qui[j], vues):
                    qui[j] = i
                    return True
        return False
    for i in range(n):
        vues = set()         # les colonnes marquées
        while not placer(i, vues):
            L = {i} | {qui[j] for j in vues}
            d = min(ecart(k, j) for k in L
                    for j in range(n) if j not in vues)
            if detail:
                print("limite", sum(u) + sum(v),
                      " bloqué pour", "ABCD"[i],
                      " correction", d)
            for k in L:
                u[k] += d
            for j in vues:
                v[j] -= d
            vues = set()
    return {i: j for j, i in qui.items()}, u, v
choix, u, v = hongroise(heures, True)
print({"ABCD"[i]: "R" + str(choix[i] + 1)
       for i in range(4)})
print("prix", u, v, " somme", sum(u) + sum(v))
T = [sum(heures[i][p[i]] for i in range(4))
     for p in permutations(range(4))]
print(len(T), "choix : le meilleur", min(T),
      " le pire", max(T), " combien à", min(T), ":",
      T.count(min(T)))
