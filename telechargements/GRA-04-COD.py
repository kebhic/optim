# OPTIM, Graphes, flots et réseaux, chapitre 4 : flot maximal et coupe minimale. Données fictives.

cap = dict(RA=5, RB=9, AC=7, BC=3, AD=3, BE=6, CD=5, CE=4,
           DH=9, EH=2)
def flot_max(cap, detail=False):
    reste = dict(cap)                    # ce que l'on peut ajouter
    for t in cap:
        reste[t[::-1]] = 0               # ce que l'on peut renvoyer
    total = 0
    while True:
        trajets = ["R"]                  # marquer depuis R
        for p in trajets:
            for (x, y), c in reste.items():
                if x == p[-1] and c > 0:
                    if all(q[-1] != y for q in trajets):
                        trajets.append(p + y)
        fin = [p for p in trajets if p[-1] == "H"]
        if not fin:                      # bloqué : c'est fini
            return total, sorted(q[-1] for q in trajets)
        t = [x + y for x, y in zip(fin[0], fin[0][1:])]
        plus = min(reste[e] for e in t)
        for e in t:
            reste[e] -= plus
            reste[e[::-1]] += plus
        total += plus
        if detail:
            print(fin[0], "+", plus, "=", total)
total, marques = flot_max(cap, True)
print("flot :", total, " lieux marqués :", *marques)
print("tuyau, un de plus, en panne")
for t in cap:
    print(t, flot_max({**cap, t: cap[t] + 1})[0],
          flot_max({**cap, t: 0})[0])
print("EH de 2 à 8 :", *(flot_max({**cap, "EH": c})[0]
                         for c in range(2, 9)))
