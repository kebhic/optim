# OPTIM, Gestion de projet : PERT et CPM, chapitre 4 : PERT et durées incertaines. Données fictives.

import random
trois = dict(A=(2, 3, 4), B=(3, 4, 8), C=(7, 8, 12), D=(1, 2, 3),
             E=(4, 6, 11), F=(3, 5, 10), G=(3, 3, 3), H=(1, 2, 3),
             I=(3, 4, 5), J=(1, 1, 1))
chemins = ["ABCHJ", "ABFGJ", "ADEHJ", "ABI"]
def tirer(a, m, b):
    """Une durée au hasard, selon la loi bêta de PERT."""
    if a == b:
        return a
    p, q = 1 + 4 * (m - a) / (b - a), 1 + 4 * (b - m) / (b - a)
    return a + (b - a) * random.betavariate(p, q)
random.seed(1)
n, fins, critique = 200_000, [], dict.fromkeys(chemins, 0)
for _ in range(n):
    d = {x: tirer(*trois[x]) for x in trois}
    long = {c: sum(d[x] for x in c) for c in chemins}
    pire = max(long, key=long.get)
    fins.append(long[pire])
    critique[pire] += 1
print("durée moyenne", round(sum(fins) / n, 1))
for k in (18, 20, 21):
    part = sum(f <= k for f in fins) / n
    print("finir en", k, ":", round(part, 2))
print("date à 90 % :", round(sorted(fins)[int(0.9 * n)], 1))
for c in chemins:
    print(c.ljust(5), "le plus long :", round(critique[c] / n, 3))
