# OPTIM, Gestion des stocks, chapitre 3 : remises, ruptures, livraison progressive. Données fictives.

D, K, i, s = 1200, 5000, 0.12, 120
seuils, prix = [0, 300, 600], [1500, 1440, 1425]
def total(Q, achat):
    return D / Q * (K + achat) + (i * achat + s * Q) / 2
def uniforme(Q):
    return Q * [c for q, c in zip(seuils, prix) if Q >= q][-1]
def tranches(Q):
    fins = seuils[1:] + [float("inf")]
    return sum(c * max(0, min(Q, f) - q)
               for q, f, c in zip(seuils, fins, prix))
for regle in (uniforme, tranches):
    Q = min(range(1, 1201), key=lambda q: total(q, regle(q)))
    print(regle.__name__, Q, round(total(Q, regle(Q))))
