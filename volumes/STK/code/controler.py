"""Rejoue les codes du chapitre 2 et recalcule ses nombres.   python volumes/STK/code/controler.py"""
from math import sqrt
from rejeu import *
rejouer("02-quantite-economique.qmd")
C = lambda q, D=1200, K=5000, h=300: D * K / q + h * q / 2; E = lambda D, K, h: sqrt(2 * K * D / h); f = lambda r: (r + 1 / r) / 2
eg(E(1200, 5000, 300), 200, "magasin"); eg(C(200), 60000, "coût minimal"); eg((900**2 + 300**2) / 2400, 375, "lots inégaux"); eg(f(1.2), 1.0167, "erreur de 44 %", 1e-4); eg(f(sqrt(2)), 3 / (2 * sqrt(2)), "puissances de deux")
for r, s in ((.5, 25), (.8, 2.5), (.9, .6), (1.1, .5), (1.25, 2.5), (1.5, 8.3), (2, 25)): dit(round((f(r) - 1) * 100, 1) == s, f"surcoût en {r}")
eg(E(3600, 2000, 40), 600, "ex 1"); eg(C(600, 3600, 2000, 40), 24000, "ex 1 coût"); eg(E(900, 2500, 50), 300, "ex 2"); eg(C(300, 900, 2500, 50), 15000, "ex 2 coût"); eg(E(1200, 1250, 300), 100, "ex 3"); eg(C(100, 1200, 1250), 30000, "ex 3 coût")
eg(2 * 3000 * 2000 / 500**2, 48, "ex 5"); eg(E(2000, 3000, 75), 400, "ex 5 Q*"); eg(C(500, 2000, 3000, 75), 30750, "ex 5 coût"); eg(C(160), 61500, "ex 6"); eg(C(240), 61000, "ex 6"); eg((240000 - 120000) / 4800, 25, "ex 7"); eg(E(1200, 5000, 345), 186.5, "ex 8", 1e-3)
eg(6e6 / 120**2 - 150, 266.7, "ex 9", 1e-3); eg(sqrt(6e6 / 350), 130.9, "ex 9 S", 1e-3); eg(C(130) - C(131), 202.3, "ex 9 onzième", 1e-3); dit(C(129) - C(130) > 200 > C(131) - C(132), "ex 9 encadrement")
eg((6e6 / 6) ** (1 / 3), 100, "ex 10"); eg(C(1200 * 8 / 52), 60192, "ex 11", 1e-4); dit(C(1200 * 8 / 52) < C(1200 * 16 / 52), "ex 11 choix"); eg(sqrt(10800 / 480000), .15, "ex 12"); eg(sqrt(10800 * 480000), 72000, "ex 12 coût"); eg(sqrt(10800 * 360000) + sqrt(10800 * 120000), 98354, "ex 12 séparés", 1e-5)
bilan()
