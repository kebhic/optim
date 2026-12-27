"""Le séchoir et les deux machines : coûts, pentes, courbures, et courbes de niveau."""
import numpy as np
from contourpy import contour_generator
def f(x, y, a=1, b=2, K=32): return a * x + b * y + K / (x * y)
def pentes(x, y, a=1, b=2, K=32): return a - K / (x * x * y), b - K / (x * y * y)
def courbures(x, y, K=32): return 2 * K / (x ** 3 * y), K / (x * y) ** 2, 2 * K / (x * y ** 3)
def c(x, y): return 10 + x * x + y * y + 3 * x * y - 5 * x - 5 * y
def niveaux(g, x, y, V):
    """Courbes de niveau de g sur la grille x, y : liste de (valeur, points)."""
    G = contour_generator(x, y, g(*np.meshgrid(x, y))); return [(v, [tuple(p) for p in L[::3]] + [tuple(L[-1])]) for v in V for L in G.lines(v) if len(L) > 6]
def descendre(g, p, pas, n):
    """Points d'une descente de gradient à pas fixe ; g donne la liste des pentes."""
    P = [tuple(map(float, p))]
    for _ in range(n): P.append(tuple(a - pas * b for a, b in zip(P[-1], g(*P[-1]))))
    return P
