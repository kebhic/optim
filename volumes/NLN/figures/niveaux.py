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
def resoudre(a, b, c, u, v):
    """Solution (d1, d2) du système a d1 + b d2 = u, b d1 + c d2 = v."""
    D = a * c - b * b; return (c * u - b * v) / D, (a * v - b * u) / D
def newton(p, n, prudent=False, but=(4, 2), tol=.01):
    """Méthode de Newton pour le séchoir : liste des points ; s'arrête à tol du but, ou hors du domaine."""
    P = [tuple(map(float, p))]
    while len(P) <= n and max(abs(P[-1][0] - but[0]), abs(P[-1][1] - but[1])) >= tol and min(P[-1]) > 0:
        x, y = P[-1]; g = pentes(x, y); d = resoudre(*courbures(x, y), -g[0], -g[1]); t = 1.; s = g[0] * d[0] + g[1] * d[1]; q = lambda: (x + t * d[0], y + t * d[1])
        while prudent and (min(q()) <= 0 or f(*q()) > f(x, y) + t * s / 4): t /= 2
        P.append(q())
    return P
def bfgs(p, n=40, but=(4, 2), tol=.01):
    """BFGS pour le séchoir, à partir de B = I : liste des triplets (point, matrice B, pas)."""
    p = np.array(p, float); B = np.eye(2); g = np.array(pentes(*p)); L = [(p, B, None)]
    while len(L) <= n and max(abs(p - but)) >= tol:
        d = -B @ g; t = 1.
        while min(p + t * d) <= 0 or f(*(p + t * d)) > f(*p) + 1e-4 * t * g @ d: t /= 2
        s = t * d; p = p + s; y = np.array(pentes(*p)) - g; g = g + y; r = s @ y
        if r > 0: M = np.eye(2) - np.outer(s, y) / r; B = M @ B @ M.T + np.outer(s, s) / r
        L.append((p, B, t))
    return L
VENTES = ((1, 40), (2, 62), (3, 79), (4, 86), (6, 96))
def gauss_newton(q=(80., .3), n=4):
    """Ajuste a (1 - exp(-b t)) aux ventes : liste des triplets (a, b, somme des carrés)."""
    T, Y = np.array(VENTES, float).T; q = np.array(q, float); L = []
    for _ in range(n + 1):
        e = np.exp(-q[1] * T); r = q[0] * (1 - e) - Y; J = np.c_[1 - e, q[0] * T * e]; L.append((*q, r @ r)); q = q - np.linalg.solve(J.T @ J, J.T @ r)
    return L
def ellipse(A, n=80):
    """Points d tels que d.A d = 1, pour une matrice A de courbures positives."""
    w, Q = np.linalg.eigh(A); return [Q @ (np.array([np.cos(u), np.sin(u)]) / np.sqrt(w)) for u in np.linspace(0, 2 * np.pi, n)]
