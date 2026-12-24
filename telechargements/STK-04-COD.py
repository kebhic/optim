# OPTIM, Gestion des stocks, chapitre 4 : le point de commande. Données fictives.

ventes = [20, 24, 30, 36, 30, 24, 20, 20]
jour = [v / 5 for v in ventes for _ in range(5)]
def cumul(t):                     # ventes du debut a t jours
    n = int(t)
    return sum(jour[:n]) + (t - n) * jour[min(n, 39)]
L, depart = 15, 152
position = lambda t: depart - cumul(t)
point = lambda t: cumul(t + L) - cumul(t)
dates = [k / 10 for k in range(0, 250)]
t1 = next(t for t in dates if position(t) <= point(t) + 1e-9)
t2 = next(t for t in dates if position(t) <= 60 + 1e-9)
for t in (t1, t2):
    print(t, round(position(t)), round(position(t) - point(t)))
