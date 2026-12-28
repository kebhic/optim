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
def cercle(g, H, D):
    """Meilleur point du modèle g.d + d.H d / 2 dans le cercle de rayon D : couple (d, mu)."""
    w, Q = np.linalg.eigh(H); u = Q.T @ g; q = lambda m: -Q @ (u / (w + m)); L = lambda m: np.linalg.norm(q(m)); a = max(0., -w[0]) + (w[0] <= 0) * 1e-12
    if w[0] > 0 and L(0) <= D: return q(0), 0.
    if L(a) < D: d = -Q @ np.r_[0., u[1:] / (w[1:] - w[0])]; return d + np.sqrt(D * D - d @ d) * Q[:, 0] * (1 if Q[0, 0] > 0 else -1), -w[0]
    b = a + np.linalg.norm(g) / D + abs(w).max()
    for _ in range(200): m = (a + b) / 2; a, b = (m, b) if L(m) > D else (a, m)
    return q(b), b
def region(p, D=1., n=60, but=(4, 2), tol=.01, F=f, G=pentes, K=None):
    """Région de confiance : liste des essais (point, rayon, d, mu, baisse prévue, baisse réelle, accepté), puis le point final."""
    K = K or (lambda x, y: (lambda a, b, c: [[a, b], [b, c]])(*courbures(x, y))); p = np.array(p, float); E = []
    while len(E) < n and max(abs(p - but)) >= tol:
        g, H = np.array(G(*p)), np.array(K(*p)); d, m = cercle(g, H, D); q = p + d; v = -(g @ d + d @ H @ d / 2); r = -np.inf if F is f and min(q) <= 0 else F(*p) - F(*q); k = r / v; E.append((p, D, d, m, v, r, k > .1))
        if k < .25: D = D / 2
        elif k > .75 and np.linalg.norm(d) > .999 * D: D = 2 * D
        if k > .1: p = q
    return E, p
def levenberg(q, m=.01, n=60, tol=1e-3):
    """Levenberg-Marquardt pour les ventes : liste des essais (a, b, mu, somme au point, somme essayée), puis le point final."""
    T, Y = np.array(VENTES, float).T; q = np.array(q, float); E = []; r = lambda q: q[0] * (1 - np.exp(-q[1] * T)) - Y
    while len(E) < n:
        e = np.exp(-q[1] * T); J = np.c_[1 - e, q[0] * T * e]; A = J.T @ J; d = np.linalg.solve(A + m * np.diag(np.diag(A)), -J.T @ r(q)); u, v = r(q) @ r(q), r(q + d) @ r(q + d); E.append((*q, m, u, v)); bon = v < u; m = m / 10 if bon else m * 10
        if bon:
            q = q + d
            if u - v < tol: break
    return E, q
def coordonnees(p, n=30, but=(4, 2), tol=.01):
    """Descente par coordonnées pour le séchoir, chauffage puis ventilation : tous les points, deux par tour."""
    x, y = map(float, p); P = [(x, y)]
    while len(P) < 2 * n and max(abs(x - but[0]), abs(y - but[1])) >= tol: x = (32 / y) ** .5; P.append((x, y)); y = (16 / x) ** .5; P.append((x, y))
    return P
MIEL = ("prix", "publicité", "revenu", "touristes", "pluie", "matchs")
def miel():
    """Magasin de miel (60 semaines simulées) : produits X'X et X'v, arrondis ; les colonnes sont centrées et de longueur 1."""
    r = np.random.default_rng(6); Z = r.normal(size=(60, 6)); Z[:, 3] = .7 * Z[:, 2] + .7 * Z[:, 3]; Z = Z - Z.mean(0); Z = Z / np.linalg.norm(Z, axis=0); v = -9 * Z[:, 0] + 6 * Z[:, 1] + 5 * Z[:, 2] + r.normal(size=60) * .35
    return (Z.T @ Z).round(2), (Z.T @ (v - v.mean())).round(1)
def seuil(z, s): return max(z - s, 0) - max(-z - s, 0)
def lasso(G, c, s, n=400):
    """Lasso par coordonnées, à partir de G = X'X (diagonale 1) et c = X'v : liste des coefficients après chaque tour."""
    G = np.array(G, float); b = np.zeros(len(c)); L = []
    for _ in range(n):
        for j in range(len(b)): b[j] = seuil(c[j] - G[j] @ b + b[j], s)
        L.append(b.copy())
    return L
def laisser_choisir(m, a=3, b=2):
    """Réglage du séchoir quand chaque unité de puissance (a x + b y) coûte m."""
    u, v = 1 + a * m, 2 + b * m; return (32 * v / u ** 2) ** (1 / 3), (32 * u / v ** 2) ** (1 / 3)
def limite(L, a=3, b=2):
    """Meilleur réglage avec a x + b y <= L : (x, y, prix)."""
    w = lambda m: (lambda p: a * p[0] + b * p[1])(laisser_choisir(m, a, b))
    if w(0) <= L + 1e-12: return (*laisser_choisir(0, a, b), 0.)
    i, j = 0., 1e4
    for _ in range(200): m = (i + j) / 2; i, j = (m, j) if w(m) > L else (i, m)
    return (*laisser_choisir(j, a, b), j)
def penalite(M, mu=0., L=10):
    """Séchoir avec 3 x + 2 y <= L, prix mu et amende au carré M : (x, y, nouveau prix)."""
    S = lambda m: (lambda p: 3 * p[0] + 2 * p[1] - L)(laisser_choisir(m)); i, j = 0., mu + 6 * M + 1
    if mu + M * S(0) <= 0: return (*laisser_choisir(0), 0.)
    for _ in range(200): m = (i + j) / 2; i, j = (m, j) if mu + M * S(m) > m else (i, m)
    return (*laisser_choisir(j), j)
UNE, DEUX = (((3, 2),), (10,)), (((3, 2), (1, 0)), (10, 1.6))
def barriere(t, limites=UNE, p=(1., 1.), tol=1e-13):
    """Minimum de f - t somme ln(marges) pour le séchoir, avec Newton depuis p : (point, prix, étapes, rapport des courbures)."""
    A, b = np.array(limites[0], float), np.array(limites[1], float); p = np.array(p, float); k = 0; B = lambda p: f(*p) - t * np.log(b - A @ p).sum() if min(p) > 0 and min(b - A @ p) > 0 else np.inf
    while True:
        s = b - A @ p; a, c_, e = courbures(*p); g = np.array(pentes(*p)) + A.T @ (t / s); H = np.array([[a, c_], [c_, e]]) + (A.T * (t / s ** 2)) @ A; d = -np.linalg.solve(H, g); u = 1.
        if -g @ d < tol or k > 200: w = np.linalg.eigvalsh(H); return p, t / s, k, w[1] / w[0]
        while B(p + u * d) > B(p) + 1e-4 * u * (g @ d) + 1e-14: u /= 2
        p = p + u * d; k += 1
def conserverie2(t):
    """Chemin central de : maximiser 4 x + 6 y, x + y <= 40, x + 2 y <= 70, x, y >= 0."""
    A = np.array([[1, 1], [1, 2], [-1, 0], [0, -1.]]); b = np.array([40, 70, 0, 0.]); c = np.array([4, 6.]); p = np.array([10., 10.]); B = lambda p: -c @ p - t * np.log(b - A @ p).sum() if min(b - A @ p) > 0 else np.inf
    for _ in range(200):
        s = b - A @ p; g = -c + A.T @ (t / s); H = (A.T * (t / s ** 2)) @ A; d = -np.linalg.solve(H, g); u = 1.
        if -g @ d < 1e-12: break
        while B(p + u * d) > B(p) + 1e-4 * u * (g @ d) + 1e-13: u /= 2
        p = p + u * d
    return p
def courbe(p): return 3 * p[0] ** 2 + 2 * p[1] ** 2 - 20
def petit(u, H, a, s):
    """Petit problème : minimum de u.d + d.H d / 2 avec a.d <= s ; couple (d, prix)."""
    d = -np.linalg.solve(H, u)
    if a @ d <= s: return d, 0.
    z = np.linalg.solve(np.block([[H, a[:, None]], [a[None], np.zeros((1, 1))]]), np.r_[-u, s]); return z[:2], z[2]
def successive(p, n=5, droite=False, avec=1, M=0.):
    """Programmation quadratique successive pour le séchoir (limite courbe, ou droite 3 x + 2 y <= 10) : liste des triplets (point, prix, part du pas) ; M > 0 juge chaque pas."""
    p = np.array(p, float); m = 0.; L = [(p, m, None)]; g = (lambda p: 3 * p[0] + 2 * p[1] - 10) if droite else courbe
    for _ in range(n):
        a, b, c_ = courbures(*p); H = np.array([[a, b], [b, c_]]) + (0 if droite else avec * m) * np.diag([6., 4.]); d, m = petit(np.array(pentes(*p)), H, np.array([3., 2.]) if droite else np.array([6 * p[0], 4 * p[1]]), -g(p)); u = 1.; F = lambda q: f(*q) + M * max(0., g(q)) if min(q) > 0 else np.inf
        while M and F(p + u * d) > F(p): u /= 2
        p = p + u * d; L.append((p, m, u))
    return L
def portefeuille(R):
    """Parts de A, B, C (rendements 4, 8, 12 ; variances 1, 4, 9 ; indépendants) au plus petit risque pour un rendement R."""
    n = 9 / 104 * (49 / 36 * R - 22 / 3); m = 9 / 104 * (48 - 22 / 3 * R); w = np.array([m + 4 * n, (m + 8 * n) / 4, (m + 12 * n) / 9])
    return w if min(w) >= 0 else np.array([0, (12 - R) / 4, (R - 8) / 4]) if R > 8 else np.array([(8 - R) / 4, (R - 4) / 4, 0])
def risque(w): return float((w[0] ** 2 + 4 * w[1] ** 2 + 9 * w[2] ** 2) ** .5)
