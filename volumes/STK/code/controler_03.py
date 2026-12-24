"""Rejoue les codes du chapitre 3 et recalcule ses nombres.   python volumes/STK/code/controler_03.py"""
from math import sqrt, ceil
from rejeu import *
rejouer("03-remises-ruptures-livraison.qmd")
D, K, h = 1200, 5000, 300; INF = float("inf")
def simuler(Q, S, P=INF, D=D, n=200000):
    """Stock positif moyen et attente moyenne, par simulation d'un cycle, sans formule."""
    T = Q / D; dt = T / n; x = S - Q if P < INF else S; pos = neg = 0; m = x
    if P < INF: x = S - Q * (1 - D / P)
    for k in range(n):
        v = (P - D) if P < INF and (k + .5) * dt < Q / P else -D
        y = x + v * dt; z = (x + y) / 2; pos += max(z, 0); neg += max(-z, 0); x = y; m = max(m, x)
    return pos / n, neg / n, m
p, a, m = simuler(400, 100, 1600); eg(p, 50, "progressif, stock moyen", 1e-3); eg(m, 100, "progressif, maximum", 1e-3); dit(a < 1e-6, "progressif, aucune attente")
Cp = lambda Q, P, D=D, K=K, h=h: D * K / Q + h * (1 - D / P) * Q / 2
dit(min(range(1, 1200), key=lambda q: Cp(q, 1600)) == 400, "progressif, recherche"); eg(Cp(400, 1600), 30000, "progressif, coût"); eg(Cp(200, 1600), 37500, "habitude de 200")
p, a, m = simuler(300, 400 / 3); eg(p, (400 / 3)**2 / 600, "attente, stock moyen", 1e-3); eg(a, (500 / 3)**2 / 600, "attente moyenne", 1e-3)
Ca = lambda Q, S, b, D=D, K=K, h=h: D * K / Q + (h * S**2 + b * (Q - S)**2) / (2 * Q)
def grille(b, D=D, K=K, h=h, N=900): return min(((Ca(Q, S, b, D, K, h), Q, S) for Q in range(1, N) for S in range(0, Q + 1)))
c, Q, S = grille(240); dit((Q, S) == (300, 133), "attente, recherche"); eg(c, 40000, "attente, coût", 1e-4); eg(4 * 5000 + 300 * p + 240 * a, 40000, "attente, total", 1e-4); eg(300 * p, 8889, "garde", 1e-3); eg(240 * a, 11111, "rabais", 1e-3)
for b, q, c, r in ((240, 300, 40000, 56), (900, 231, 51962, 25), (2700, 211, 56921, 10)): t = b / (h + b); dit((round(200 / sqrt(t)), round(60000 * sqrt(t)), round(100 * (1 - t))) == (q, c, r), f"tableau b = {b}")
eg((500 / 3) / 1200 * 12, 1 + 20 / 30, "attente la plus longue, mois")
# remises
def uni(se, pr, D, K, i, s): return lambda Q, k=None: (lambda c: D * c + D * (K if k is None else k(Q)) / Q + (i * c + s) * Q / 2)([c for q, c in zip(se, pr) if Q >= q][-1])
def tra(se, pr, D, K, i, s):
    def f(Q): A = sum(c * max(0, min(Q, e) - q) for q, e, c in zip(se, se[1:] + [INF], pr)); return D * (K + A) / Q + (i * A + s * Q) / 2
    return f
T = ([0, 300, 600], [1500, 1440, 1425], D, K, .12, 120); F = uni(*T); G = tra(*T); arg = lambda f, a=1, b=3000: min(range(a, b), key=f)
dit(arg(F) == 300, "uniforme, recherche"); eg(F(300), 1791920, "uniforme"); eg(F(600), 1807300, "seuil 600"); eg(F(200), 1860000, "sans remise")
dit(arg(G) == 434, "tranches, recherche"); eg(G(434), 1856212, "tranches", 1e-6); eg(1860000 - 1856212, 3788, "économie par tranches")
for a_, c, r, t in ((0, 1500, 200, 1860000), (18000, 1440, 434, 1856212), (27000, 1425, 514, 1861115)):
    hj = .12 * c + 120; dit(round(sqrt(2 * (K + a_) * D / hj)) == r and round(D * c + .06 * a_ + sqrt(2 * (K + a_) * D * hj)) == t, f"tranches, prix {c}")
for q in (300, 600): dit(G(q - 1) < G(q) or G(q + 1) < G(q), f"le seuil {q} n'est pas un minimum")
import random; random.seed(1); ok = ok2 = True
for _ in range(300):  # théorèmes sur des tarifs tirés au hasard
    se = [0] + sorted(random.sample(range(20, 900), 3)); pr = sorted(random.sample(range(800, 1600), 4), reverse=True); i, s = random.random() * .3, random.random() * 200 + 5; t = (se, pr, D, K, i, s); f, g = uni(*t), tra(*t)
    x = [max(sqrt(2 * K * D / (i * c + s)), q) for c, q in zip(pr, se)]; v = min(D * c + D * K / y + (i * c + s) * y / 2 for c, y in zip(pr, x)); ok &= abs(min(f(q) for q in range(1, 4000)) - v) < 30 and min(f(q) for q in range(1, 4000)) >= v - 1e-6
    aj = [0]
    for j in range(1, 4): aj.append(aj[-1] + (pr[j - 1] - pr[j]) * se[j])
    w = min(D * c + i * a_ / 2 + sqrt(2 * (K + a_) * D * (i * c + s)) for a_, c in zip(aj, pr)); mg = min(g(q) for q in range(1, 9000)); ok2 &= mg >= w - 1e-6 and mg - w < 30
dit(ok, "théorème, remise uniforme, 300 tarifs"); dit(ok2, "théorème, tranches, 300 tarifs")
# exercices
f = lambda q: Cp(q, 10000, 3600, 1600, 50); dit(arg(f) == 600, "ex 1"); eg(f(600), 19200, "ex 1 coût"); eg(600 * .64, 384, "ex 1 max"); eg(.06 * 365, 22, "ex 1 jours", .01)
c, Q, S = grille(80, 1800, 2000, 45); dit((Q, S) == (500, 320), "ex 2"); eg(c, 14400, "ex 2 coût")
t = ([0, 400], [400, 380], 1000, 2000, .25, 0); f = uni(*t); dit(arg(f) == 400, "ex 3"); eg(f(400), 404000, "ex 3"); eg(f(200), 420000, "ex 3 sans remise"); g = tra(*t); dit(arg(g) == 200, "ex 8"); eg(g(459), 424589, "ex 8", 1e-6)
eg(60000 * (1 - sqrt(.9)), 3079, "ex 4", 1e-3); eg((1791920 - 46000) / 1236, 1412.56, "ex 5", 1e-5)
for c, r in ((1412, 600), (1413, 300)): dit(arg(uni([0, 300, 600], [1500, 1440, c], D, K, .12, 120)) == r, f"ex 5, prix {c}")
for q, r in ((853, True), (854, False)): dit((min(uni([0, q], [1500, 1440], D, K, .12, 120)(x) for x in range(q, 2000)) < 1860000) == r, f"ex 6, seuil {q}")
m = min(Cp(q, 1600, K=8000) for q in range(1, 2000)); eg(m, 37947, "ex 7", 1e-4); eg((60000 - m) / 1200, 18.4, "ex 7 par sac", 2e-3)
def comb(Q, S, P=1600, b=240): p, a, _ = simuler(Q, S, P, n=4000); return D * K / Q + h * p + b * a
dit(min(((comb(Q, S), Q, S) for Q in range(540, 661, 20) for S in range(40, 100, 1)))[1] == 600, "ex 9"); eg(comb(600, 600 / 4 * 4 / 9), 20000, "ex 9 coût", 1e-3)
N = lambda Q, m: m * Q - K - h * Q * Q / 2 / D; dit(max(N(q, 50.5) for q in range(1, 2000)) > 0 > max(N(q, 49.5) for q in range(1, 2000)), "ex 10, marge 50")
dit(all(max((N(q, 60) / (q / D + u), -u) for q in range(1, 900, 1) for u in (0, .01, .1))[1] == 0 for _ in (0,)), "ex 10, u = 0")
k = lambda Q: K * ceil(Q / 150); f = lambda Q: D * k(Q) / Q + h * Q / 2; dit(arg(f) == 150, "ex 11"); eg(f(150), 62500, "ex 11 coût"); F2 = uni([0, 300], [1500, 1440], D, K, .12, 120); dit(arg(lambda q: F2(q, k)) == 300, "ex 11 remise"); eg(F2(300, k), 1811920, "ex 11 remise, coût"); eg(1862500 - 1811920, 50580, "ex 11 économie")
eg(1.25 + sqrt(.5625), 2, "ex 12"); eg((2 + .5) / 2, 1.25, "ex 12 vérification")
bilan()
