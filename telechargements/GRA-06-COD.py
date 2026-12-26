# OPTIM, Graphes, flots et réseaux, chapitre 6 : le problème de transport. Données fictives.

prix = [[2, 8, 8, 4], [6, 5, 1, 9], [9, 4, 8, 1]]
def coin(offre, demande):                # coin nord-ouest
    o, d, x, i, j = list(offre), list(demande), {}, 0, 0
    while j < len(d):
        x[i, j] = t = min(o[i], d[j])
        o[i] -= t
        d[j] -= t
        if o[i] == 0 and i < len(o) - 1:
            i += 1
        else:
            j += 1
    return x                       # toujours m + n - 1 cases
def prix_lieux(x):
    p, q = {0: 0}, {}                    # l'usine A vaut 0
    while len(p) + len(q) < len(x) + 1:
        for i, j in x:
            if i in p:
                q[j] = p[i] + prix[i][j]
            elif j in q:
                p[i] = q[j] - prix[i][j]
    return p, q
def cycle(x, case):   # le cycle fermé par la case
    c = set(x) | {case}
    while True:                          # on retire les bouts
        seuls = {a for a in c
                 if sum(b[0] == a[0] for b in c) == 1
                 or sum(b[1] == a[1] for b in c) == 1}
        if not seuls:
            break
        c -= seuls
    tour, ligne = [case], True
    while len(tour) < len(c):
        a = tour[-1]
        tour.append(next(b for b in c if b != a and
                         b[not ligne] == a[not ligne]))
        ligne = not ligne
    return tour
def cout(x):
    return sum(t * prix[i][j] for (i, j), t in x.items())
def transport(offre, demande, detail=False):
    x = coin(offre, demande)
    while True:
        p, q = prix_lieux(x)
        e = {(i, j): prix[i][j] - q[j] + p[i]
             for i in p for j in q}
        case = min(e, key=e.get)
        if detail:
            print("coût", cout(x), " plus petit écart", e[case],
                  "en", "ABC"[case[0]] + str(case[1] + 1))
        if e[case] >= 0:
            return x
        tour = cycle(x, case)
        t = min(x[a] for a in tour[1::2])
        sort = next(a for a in tour[1::2] if x[a] == t)
        x[case] = 0
        for k, a in enumerate(tour):
            x[a] += -t if k % 2 else t
        del x[sort]
x = transport([60, 30, 30], [30, 10, 40, 40], True)
print({"ABC"[i] + str(j + 1): t
       for (i, j), t in sorted(x.items())})
y = transport([60, 40, 30], [40, 10, 40, 40])
print("B et la ville 1, 10 de plus :", cout(y))
