# OPTIM, Gestion des stocks, chapitre 9 : plusieurs produits sous contrainte. Données fictives.

def cout(q):
    K, D, h = (5000, 4000, 5000), (1200, 250, 160), (300, 200, 160)
    return sum(k * d / x + g * x / 2
               for k, d, g, x in zip(K, D, h, q))
meilleur = (1e9, None)
for ciment in range(1, 301):
    for isolant in range(1, 188):
        reste = 3000 - 10 * ciment - 16 * isolant   # en centimetres
        if reste < 4:                               # de metre carre
            break
        carrelage = min(100, reste // 4)
        q = (ciment, carrelage, isolant)
        meilleur = min(meilleur, (cout(q), q))
print(round(meilleur[0]), meilleur[1])
