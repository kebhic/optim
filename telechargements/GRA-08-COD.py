# OPTIM, Graphes, flots et réseaux, chapitre 8 : couplages. Données fictives.

accords = {"A": [1, 2], "B": [1, 4, 5], "C": [3],
           "D": [3, 4], "E": [3, 4]}
def explorer(x, qui):        # qui : stage -> étudiant
    vient, vus = {}, [x]     # d'où l'on vient
    for e in vus:            # la liste grandit
        for s in accords[e]:
            if s not in vient:
                vient[s] = e
                if s not in qui:
                    return s, vient, vus
                vus.append(qui[s])
    return None, vient, vus
def echanger(x, s, vient, qui):
    texte = []
    while True:
        e = vient[s]
        avant = [k for k in qui if qui[k] == e]
        qui[s] = e
        texte = [f"{e} prend S{s}"] + texte
        if e == x:
            return ", ".join(texte)
        s = avant[0]
qui = {}
for x in accords:
    s, vient, vus = explorer(x, qui)
    if s:
        print(echanger(x, s, vient, qui))
    else:
        print(x, "bloqué :", sorted(vus), "veulent",
              sorted(vient))
print("placés :", len(qui))
def stable(choix, stages):   # les étudiants demandent
    qui, rang, libres = {}, dict.fromkeys(choix, 0), list(choix)
    n = 0                    # nombre de demandes
    while libres:
        x = libres.pop(0)
        s = choix[x][rang[x]]
        rang[x] += 1
        n += 1
        y = qui.get(s)
        if y is None:
            qui[s] = x
        elif stages[s].index(x) < stages[s].index(y):
            qui[s] = x
            libres.append(y)      # y est refusé
        else:
            libres.append(x)      # x est refusé
    return qui, n
print(stable({"P": "XYZ", "Q": "XYZ", "R": "YXZ"},
             {"X": "RQP", "Y": "PQR", "Z": "PQR"}))
