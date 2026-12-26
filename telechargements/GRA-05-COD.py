# OPTIM, Graphes, flots et réseaux, chapitre 5 : flot à coût minimal. Données fictives.

from math import inf
prix = dict(RA=9, RB=6, AC=1, BC=3, AD=8, BE=3, CD=5, CE=7,
            DH=2, EH=9)
cap = dict(RA=5, RB=9, AC=7, BC=3, AD=3, BE=6, CD=5, CE=4,
           DH=9, EH=6)
def moins_cher(cap, demande, detail=False):
    reste = {**cap, **{t[::-1]: 0 for t in cap}}
    cout = {**prix, **{t[::-1]: -prix[t] for t in prix}}
    envoye = total = 0
    while envoye < demande:
        d = {x: (inf, "") for x in "RABCDEH"}
        d["R"] = (0, "R")
        for _ in range(6):                   # Bellman-Ford
            for (x, y), c in reste.items():
                if c > 0 and d[x][0] + cout[x + y] < d[y][0]:
                    d[y] = (d[x][0] + cout[x + y], d[x][1] + y)
        p, t = d["H"]
        if p == inf:
            return None                      # demande impossible
        arcs = [x + y for x, y in zip(t, t[1:])]
        plus = min([demande - envoye] + [reste[e] for e in arcs])
        for e in arcs:
            reste[e] -= plus
            reste[e[::-1]] += plus
        envoye += plus
        total += plus * p
        if detail:
            print(t, ":", plus, "à", p, "dinars, total", total)
    return total
base = moins_cher(cap, 10, True)
print("demande de 1 à 14 :")
print(*(moins_cher(cap, v) for v in range(1, 15)))
for t in cap:                                # un m3 de plus
    gain = base - moins_cher({**cap, t: cap[t] + 1}, 10)
    if gain:
        print("agrandir", t, ": gain", gain)
