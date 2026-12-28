"""Les cinq sites du nouveau marché, et les calculs communs du volume. Données fictives."""
import numpy as np
NOMS = "ABCDE"
CRITERES = ("coût", "trajet", "étals", "calme")
SENS = np.array([-1, -1, 1, 1])  # -1 : à diminuer, 1 : à augmenter
SITES = np.array([[55, 20, 110, 4], [60, 22, 130, 6], [70, 30, 90, 7], [70, 10, 100, 8], [30, 22, 90, 4.]])
POIDS = np.array([.35, .25, .25, .15])
def domine(a, b, s=SENS):
    """Vrai si a domine b : aussi bon partout, et meilleur au moins une fois."""
    a, b = np.asarray(a) * s, np.asarray(b) * s; return bool((a >= b).all() and (a > b).any())
def restantes(X, s=SENS):
    """Numéros des options non dominées."""
    return [i for i in range(len(X)) if not any(domine(X[j], X[i], s) for j in range(len(X)))]
def notes(X=SITES, s=SENS):
    """Notes de 0 (le pire) à 1 (le meilleur) sur chaque critère."""
    Y = np.asarray(X, float) * s; return (Y - Y.min(0)) / (Y.max(0) - Y.min(0))
def somme(X=SITES, w=POIDS, s=SENS): return notes(X, s) @ (np.asarray(w) / sum(w))
def moyenne_restantes(n, k):
    """Nombre moyen d'options non dominées, avec n options et k critères tirés au hasard, indépendants et sans égalité."""
    v = [1.] * n
    for _ in range(k - 1): v = list(np.cumsum([x / (i + 1) for i, x in enumerate(v)]))
    return v[-1]
