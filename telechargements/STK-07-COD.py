# OPTIM, Gestion des stocks, chapitre 7 : le vendeur de journaux. Données fictives.

from math import sqrt
from statistics import NormalDist
N = NormalDist()
h, Q, D, mu, s = 300, 200, 1200, 60, sqrt(60)
def cout(r, prix):
    z = (r - mu) / s
    manque = s * (N.pdf(z) - z * (1 - N.cdf(z)))
    return h * (r - mu) + prix * D / Q * manque
for prix in (500, 1000, 5000):
    essais = [k / 10 for k in range(600, 1000)]
    r = min(essais, key=lambda r: cout(r, prix))
    risque = 1 - N.cdf((r - mu) / s)
    print(prix, r, round(risque, 3), h * Q / (prix * D))
