"""Rejoue les codes du chapitre 1 et recalcule ses nombres.   python volumes/LIN/code/controler_01.py"""
import sys
from itertools import combinations
from math import comb
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_01 import A, B, G, usage, gain, cuve
rejouer("01-formuler.qmd")
M = np.array(A); b = np.array(B)
def pl(c, A_, b_, libre=()): r = linprog(-np.array(c, float), A_, b_, bounds=[(None, None) if j in libre else (0, None) for j in range(len(c))]); return round(-r.fun, 6), r.x.round(6).tolist()
limite = lambda y, c=G, N=M, d=b: round(float(np.dot(y, d)), 9) if min(y) >= 0 and all(np.array(N).T @ np.array(y) >= np.array(c) - 1e-9) else None
dit(pl(G, M, b) == (220, [10, 0, 30]) and limite((2, 2, 0)) == 220 and usage((10, 0, 30)) == (40, 70, 40), "la conserverie et son certificat")
dit([min(q / a for q, a in zip(B, M[:, j])) for j in range(3)] == [40, 20, 35] and [gain(x) for x in ((40, 0, 0), (0, 20, 0), (0, 0, 35))] == [160, 180, 210], "un seul produit"); dit((M.T @ [2, 2, 0]).tolist() == [4, 10, 6], "valeur des ressources")
N = [[1, 0, 1, 0], [0, 1, 0, 1], [-1, 3, 0, 0], [0, 0, -3, 1]]; dit(pl((6, 6, 4, 4), N, (30, 30, 0, 0)) == (300, [22.5, 7.5, 7.5, 22.5]) and limite((7, 3, 1, 1), (6, 6, 4, 4), N, (30, 30, 0, 0)) == 300, "mélanges"); dit((9 * 22.5 + 5 * 7.5) / 30 == 8 and (9 * 7.5 + 5 * 22.5) / 30 == 6, "notes 8 et 6")
C = [max(6 * (x + y) if x >= 3 * y else 0, 4 * (x + y) if 3 * x >= y else 0) for x in np.arange(0, 30.5, .5) for y in np.arange(0, 30.5, .5)]; dit(max(C) == 240 and (cuve(10), cuve(30), cuve(20), cuve(11), cuve(0)) == (240, 240, 200, 164, 180), "une seule cuve, 3 721 essais")
E = np.hstack([M, -np.eye(3)[:, :1]]); dit(pl((*G, -3), E, b, (3,)) == (225, [0, 0, 35, -5]) and limite((3, 1.5, 0)) == 225 and (M.T @ [3, 1.5, 0]).tolist() == [4.5, 10.5, 6], "acheter ou vendre")
S = np.hstack([M, np.eye(3)]); base = []
for J in combinations(range(6), 3):
    if abs(np.linalg.det(S[:, J])) > 1e-9: x = np.zeros(6); x[list(J)] = np.linalg.solve(S[:, J], b); base.append(x.round(6))
dit(comb(6, 3) == 20 and max(float(np.dot(G, x[:3])) for x in base if min(x) >= 0) == 220, "vingt choix, le meilleur donne 220")
# exercices
dit([usage(x) for x in ((20, 10, 0), (10, 5, 20), (0, 10, 25), (5, 1, 32))] == [(40, 50, 50), (40, 65, 45), (45, 80, 55), (39, 72, 40)] and gain((20, 10, 0)) == 170 and gain((10, 5, 20)) == 205, "ex 1")
s = np.array((2, 1, 2)); dit(np.dot((2, 2, 0), (1, 3, 1)) == 8 and np.dot((2, 2, 0), s) == 6 and (M @ [7, 0, 31] + s).tolist() == [40, 70, 40] and gain((7, 0, 31)) + 7 == 221, "ex 2")
dit(pl((4, 10, 6), M, b)[0] == 220 and pl((4, 11, 6), M, b) == (230, [0, 10, 20]) and limite((4, 1, 0), (4, 11, 6)) == 230, "ex 5"); dit(pl((*G, -2), E, b, (3,))[0] == 220 and gain((0, 0, 35)) + 10 == 220 and pl((*G, -1), E, b, (3,)) == (250, [70, 0, 0, 30]) and limite((1, 3, 0)) == 250, "ex 6")
dit(all(abs(pl((6, 6, 4, 4), N, (a, 30, 0, 0))[0] - 7 * a - 90) < 1e-6 for a in range(10, 91, 5)), "ex 7, seize valeurs de A"); v = [cuve(k, 7) for k in range(31)]; dit([v[k] for k in (0, 10, 11, 20, 30, 21)] == [210, 280, 164, 200, 240, 204] and max(v) == 280 and all(v[k] < v[k + 1] for k in range(11, 30)), "ex 8")
P = [[1, 1, 1], [0, 0, 1], [1, -3, 0]]; dit(pl((5, 4, 8), P, (100, 20, 0)) == (540, [60, 20, 20]) and limite((4.75, 3.25, .25), (5, 4, 8), P, (100, 20, 0)) == 540, "ex 9"); r = linprog([-4, -9, -6, 3, -4], np.hstack([E, -E[:, 3:]]), b); dit(r.status == 3 and pl((*G, -3, 2), np.hstack([E, -E[:, 3:]]), b)[0] == 220, "ex 11 : gain sans limite, puis modèle juste")
dit(comb(20, 10) == 184756, "ex 12"); bilan()
