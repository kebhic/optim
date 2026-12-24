"""Rejoue les codes du chapitre 4 et recalcule ses nombres.   python volumes/STK/code/controler_04.py"""
from math import ceil
import random
from rejeu import *
rejouer("04-point-de-commande.qmd")
random.seed(4)
def simuler(delai, r, d=4, Q=200, J=3000, R=1, p0=None, pas=1, seule=False):
    """Un magasin, pas à pas : livraison, contrôle, commande, ventes. Rend les stocks avant livraison, le minimum, la moyenne et les états à la commande."""
    s = d * 0 + (p0 if p0 is not None else r + Q); route = []; avant, etats, som, n, mini = [], [], 0, 0, s
    for j in range(J):
        for x in [x for x in route if x == j]: avant.append(s); s += Q; route.remove(x)
        if j % R == 0 and s + Q * len(route) <= r and not (seule and route):
            etats.append((len(route), s)); route.append(j + delai())
        if j > J // 3: som += s - d / 2; n += 1
        s -= d
        if j > J // 3: mini = min(mini, s)
    return avant, mini, som / n, etats
for L, r, m, dep in ((15, 60, 0, 60), (70, 280, 1, 80), (120, 480, 2, 80)):
    a, mi, moy, e = simuler(lambda: L, r); dit(mi == 0 and set(a[5:]) == {0} and set(e[5:]) == {(m, dep)}, f"délai {L} : point {r}, {m} en route, {dep} au dépôt"); eg(moy, 100, f"délai {L}, stock moyen", 1e-3); dit(simuler(lambda: L, r - 1)[1] < 0, f"délai {L} : {r - 1} ne suffit pas")
    dit(ceil(L / 50) - 1 == m and 4 * L - 200 * m == dep, "formule")
for L in range(1, 260, 3): 
    e = simuler(lambda: L, 4 * L, J=2000)[3][6:]
    if set(e) != {(ceil(L / 50) - 1, 4 * L - 200 * (ceil(L / 50) - 1))}: dit(False, f"commandes en route, délai {L}")
dit(True, "commandes en route, 87 délais")
eg(simuler(lambda: 15, 80)[2] - 100, 20, "commander à 80", 2e-3); dit(simuler(lambda: 15, 50)[1] < 0, "commander à 50"); 
a, *_ = simuler(lambda: 15, 50, p0=250); a = a[3:]; eg(sum(a) / len(a), -10, "manque à 50", .25)
eg(1 - 200 / 280, .29, "une seule commande", .02); dit(simuler(lambda: 70, 280, seule=True)[1] < -500, "une seule commande : rupture qui s'aggrave")
eg(60 * 180, 10800, "en route, 15 jours"); eg(280 * 180, 50400, "en route, 70 jours")
v = [20, 24, 30, 36, 30, 24, 20, 20]; dit([sum(v[i:i + 3]) for i in range(6)] == [74, 90, 96, 90, 74, 64], "points, saison"); dit([152 - sum(v[:i]) for i in range(4)] == [152, 132, 108, 78], "positions"); eg(15 + 36 + 30 + 12, 93, "milieu de la semaine 3"); eg(18 + 30 + 24 + 10, 82, "attendre 60")
# délai irrégulier
pire = 1e9; rest = set()
for g in range(40):
    a, mi, moy, _ = simuler(lambda: random.randint(12, 18), 72, J=6000); pire = min(pire, mi); rest |= set(a[2:])
dit(pire >= 0 and min(rest) == 0 and max(rest) == 24, "bornes : aucune rupture, reste de 0 à 24"); eg(sum(simuler(lambda: random.randint(12, 18), 72, J=60000)[2] for _ in range(5)) / 5, 112, "bornes, stock moyen", 4e-3); eg(4 * 3 * 300, 3600, "prix"); eg(4 * 300, 1200, "16 jours au plus")
dit(simuler(lambda: 18, 71)[1] < 0, "71 ne suffit pas")
# contrôle périodique
dit(all(simuler(lambda: 15, 80, R=5, p0=p)[1] >= 0 for p in range(81, 300)), "contrôle, 80 suffit"); dit(any(min(simuler(lambda: 15, 79, R=5, p0=p, J=60)[0] or [0]) < 0 for p in (79.5,)), "contrôle, 79 ne suffit pas")
dit(max(max(simuler(lambda: 15, 80, R=5, p0=p)[0][1:]) for p in range(81, 300)) <= 20, "contrôle, reste au plus 20")
# exercices
f = lambda L, r, **k: simuler(lambda: L, r, d=12, Q=240, **k)
dit(f(8, 96)[1] == 0 and set(f(8, 96)[3][3:]) == {(0, 96)}, "ex 1"); dit(f(50, 600)[1] == 0 and set(f(50, 600)[3][5:]) == {(2, 120)}, "ex 2"); eg(90 + 480 - 30, 540, "ex 3"); eg(1200 * 20, 24000, "ex 5"); eg(280 * .12 * 1480, 49728, "ex 5 route"); eg(49728 - 10800, 38928, "ex 5 supplément")
w = [40, 50, 70, 90, 60, 50, 40, 30]; dit([w[i] + w[i + 1] for i in range(7)] == [90, 120, 160, 150, 110, 90, 70], "ex 6"); eg(210 - 5 / 6 * 70, 70 / 6 + 90 + 5 / 6 * 60, "ex 6 vérification")
eg(12 * 3 * 50, 1800, "ex 7"); dit(all(simuler(lambda: random.randint(5, 9), 108, d=12, Q=240)[1] >= 0 for _ in range(20)), "ex 7 sans rupture")
dit(all(f(8, 168, R=6, p0=p)[1] >= 0 for p in range(169, 420)), "ex 8"); eg(-min(min(f(8, 96, R=6, p0=p, J=40)[0]) for p in (96.01, 100, 120)), 72, "ex 8 manque", 1e-3)
n = [sum(1 for k in range(-9, 200) if 0 <= t / 10 - 50 * k < 70) for t in range(0, 50000)]; dit(set(n) == {1, 2}, "ex 9"); eg(sum(x == 2 for x in n) / len(n), .4, "ex 9 part"); eg(sum(n) / len(n), 1.4, "ex 9 moyenne")
S = 400 / 3; eg(60 - (300 - S), -107, "ex 10", 5e-3); eg((300 - S) / 4, 41.7, "ex 10 délai", 1e-3); eg(90 - 36, 54, "ex 11")
def dep(seq, r, d, Q):  # ventes et délais variables
    s, route, mi = r + Q, [], 1e9
    for j in range(3000):
        s += Q * route.count(j); route = [x for x in route if x > j]
        if s + Q * len(route) <= r: route.append(j + seq())
        s -= d(); mi = min(mi, s)
    return mi
dit(all(dep(lambda: random.randint(12, 18), 90, lambda: random.randint(3, 5), 200) >= 0 for _ in range(60)), "ex 11 sans rupture"); dit(all(dep(lambda: random.randint(2, 10), 40, lambda: 4, 20) >= 0 for _ in range(60)), "ex 12, commandes qui se dépassent")
bilan()
