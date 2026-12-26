"""Rejoue les codes du chapitre 8 et recalcule ses nombres.   python volumes/PRJ/code/controler_08.py"""
import random, re, sys
from itertools import permutations
from pathlib import Path
from rejeu import *
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "figures"))
from figures_08 import *
rejouer("08-projets.qmd"); q = (V / "chapitres/08-projets.qmd").read_text(encoding="utf8"); O = ["".join(o) for o in permutations("ECS")]; NO = dict(E="école", C="crèche", S="salle")
def rang(D, h): return "".join(sorted(D, key=lambda p: -h[p] / D[p]))
def cout(o, D, h): return prix(suite(o, D), h)
def permis(s): return max(charge(s, BE8, DU8)) <= 5 and all(s[x] >= s[p] + DU8[p] for x in AV8 for p in AV8[x]) and set(s) == set(AV8)
dit(re.findall(r"^\| ([U-XP-R]) \| [^|]* \| (\d+) \| ([^|]*?) ?\| (\d+) \|$", q, re.M) == [(x, str(DU8[x]), ", ".join(AV8[x]), str(BE8[x])) for x in "UVWXPQR"], "tableau des tâches")
seul = {p: min(liste(o, 5, BE8, {x: AV8[x] for x in v}, DU8)[1] for o in ordres({x: AV8[x] for x in v})) for p, v in TACHES.items()}; W = {p: sum(BE8[x] * DU8[x] for x in v) for p, v in TACHES.items()}; dit(seul == SEUL and W == dict(C=69, E=18, S=33) and sum(W.values()) == 120, "durées seules et travail")
dit(all(tot({x: AV8[x] for x in v}, DU8)[1] == seul[p] for p, v in TACHES.items() if p != "C"), "école et salle : plus long chemin")
L = [(o, tuple(int(v) for v in m[:3]), int(m[3].replace(" ", ""))) for o in O for m in re.findall(rf"^\| {', '.join(NO[p] for p in o)} \| (\d+) \| (\d+) \| (\d+) \| (\d \d+) \|$", q, re.M)]; A = [(o, tuple(suite(o)[p] for p in "ECS"), prix(suite(o))) for o in O]; B = [(o, tuple(priorite(o)[1][p] for p in "ECS"), prix(priorite(o)[1])) for o in O]
dit(len(L) == 12 and all(x in L for x in A + B), "tableaux des six ordres, deux façons"); dit(rang(SEUL, ATTENTE) == "ECS" == min(O, key=lambda o: prix(suite(o))) == min(O, key=lambda o: prix(priorite(o)[1])) and max(a[2] for a in A) - 2088 == 272, "règle de Smith")
dit(all(b[2] < a[2] for a, b in zip(A, B)) and all(permis(priorite(o)[0]) for o in O), "mélanger améliore les six ordres"); s = priorite("ECS")[0]; dit([s[x] for x in "UVWXABDP"] == [0, 2, 2, 5, 4, 7, 7, 6], "premières tâches placées")
dit({p: suite("ECS")[p] - PROMIS[p] for p in "ECS"} == dict(E=-2, C=4, S=6) and min(pire(suite(o)) for o in O) == 6, "dates promises")
G = q[q.index("| Moins cher |"):]; G = [[int(v.replace(" ", "").replace("−", "-")) for v in re.search(rf"^\| {n} \| (.*?) \|$", G, re.M)[1].split(" | ")] for n in ("École", "Crèche", "Salle", "Coût", "Pire retard")]
for r, k in enumerate(("cout", "fin", "dates")): s, f = melange(MIEUX[k]); dit(permis(s) and [g[r] for g in G] == [*(f[p] for p in "ECS"), prix(f), pire(f)], f"calendrier du but « {k} »")
s, f = melange(MIEUX["cout"]); c = charge(s, BE8, DU8); dit(all(v == 5 for v in c[2:21]) and c[1] < 5 and c[21] < 5, "équipe complète de 2 à 21"); dit(prix(suite(rang({p: W[p] / 5 for p in W}, ATTENTE), {p: W[p] / 5 for p in W})) - 1387.2 < 1e-9, "limite 1 387,2"); dit(1872 - 300 + 96 == 1668, "gain de 204")
ok = dict(smith=1, echange=1, dates=1, partage=1, limite=1, desordre=1)
for g in range(200):
    r = random.Random(g); N = "PQRST"[:r.randint(2, 5)]; D = {p: r.randint(1, 7) for p in N}; h = {p: r.randint(0, 9) for p in N}; b = {p: r.randint(1, 20) for p in N}; T = ["".join(o) for o in permutations(N)]; m = min(cout(o, D, h) for o in T); z = rang(D, h)
    ok["smith"] &= cout(z, D, h) == m; ok["dates"] &= pire(suite(sorted(N, key=b.get), D), b) == min(pire(suite(o, D), b) for o in T); o = r.choice(T); i = r.randrange(len(N) - 1); e = o[:i] + o[i + 1] + o[i] + o[i + 2:]; ok["echange"] &= cout(e, D, h) - cout(o, D, h) == h[o[i]] * D[o[i + 1]] - h[o[i + 1]] * D[o[i]]
    ok["desordre"] &= cout(o, D, h) - m == sum(h[x] * D[y] - h[y] * D[x] for k, x in enumerate(z) for y in z[k + 1:] if o.index(y) < o.index(x)); w = [p for p in N for _ in range(D[p])]; r.shuffle(w); f = {p: max(k + 1 for k, x in enumerate(w) if x == p) for p in N}; u = suite(sorted(N, key=f.get), D); ok["partage"] &= all(u[p] <= f[p] for p in N)
    # limite : trois projets de une à trois tâches, une équipe de K personnes
    K = r.randint(2, 4); X = "abcdef"; pr = {x: r.choice("PQR") for x in X}; pr |= dict(a="P", b="Q", c="R"); dx = {x: r.randint(1, 4) for x in X}; bx = {x: r.randint(1, K) for x in X}; s = liste("".join(r.sample(X, 6)), K, bx, dict.fromkeys(X, ""), dx)[0]; f = {p: max(s[x] + dx[x] for x in X if pr[x] == p) for p in "PQR"}; w = {p: sum(bx[x] * dx[x] for x in X if pr[x] == p) / K for p in "PQR"}; hh = {p: r.randint(1, 9) for p in "PQR"}; ok["limite"] &= prix(f, hh) >= cout(rang(w, hh), w, hh) - 1e-9
for n, v in ok.items(): dit(bool(v), f"résultat « {n} » sur 200 cas au hasard")
# exercices
D, h = dict(A=5, B=2, C=4), dict(A=10, B=6, C=4); T = {"".join(o): cout(o, D, h) for o in permutations("ABC")}; dit((T["ABC"], T["BAC"], T["CAB"]) == (136, 126, 172) and min(T.values()) == 126 and max(T.values()) == 172, "ex 1"); dit(sum(suite("abcd", dict(a=3, b=1, c=4, d=2)).values()) == 25 and sum(suite("bdac", dict(a=3, b=1, c=4, d=2)).values()) == 20, "ex 2")
D, b = dict(A=4, B=3, C=2), dict(A=9, B=3, C=6); dit([{p: suite(o, D)[p] - b[p] for p in "ABC"} for o in ("BCA", "CBA")] == [dict(A=0, B=0, C=-1), dict(A=0, B=2, C=-4)], "ex 3"); w = "ABC" * 4; dit([w.rindex(p) + 1 for p in "ABC"] == [10, 11, 12], "ex 4")
h = {**ATTENTE, "S": 30}; dit(rang(SEUL, h) == "ESC" and (cout("ESC", SEUL, h), cout("ECS", SEUL, h)) == (2328, 2448) and cout("ECS", SEUL, {**ATTENTE, "S": 24}) == cout("ESC", SEUL, {**ATTENTE, "S": 24}), "ex 5")
D, h, b = dict(A=6, B=4), dict(A=30, B=8), dict(A=14, B=5); dit((cout("AB", D, h), cout("BA", D, h), pire(suite("AB", D), b), pire(suite("BA", D), b)) == (260, 332, 5, -1), "ex 6")
a = {x: AV8[x] for x in "UVWXPQR"}; Z = {o: liste(o, 5, BE8, a, DU8)[0] for o in ("UVWXPQR", "PQRUVWX", "PUVQRWX")}; dit(Z == {"UVWXPQR": dict(U=0, V=2, W=2, X=5, P=5, Q=8, R=13), "PQRUVWX": dict(P=0, Q=3, R=8, U=0, V=8, W=10, X=12), "PUVQRWX": dict(P=0, U=0, V=3, Q=6, R=11, W=2, X=6)} and [20 * (z["X"] + 1 + z["R"] + 2) for z in Z.values()] == [420, 460, 400], "ex 7")
D, h = dict(N=4, C=20, S=10), dict(N=12, C=48, S=20); dit([cout(o, D, h) - 1560 for o in ("NCS", "CNS", "CSN")] == [320, 368, 408] and rang(D, h) == "NCS", "ex 8"); dit((7 + 6 * .5, 8 + 7 * .5, 4 + .5 + 4) == (10, 11.5, 8.5), "ex 9"); dit(112 + 80 + 80 == 272 == cout("SCE", SEUL, ATTENTE) - 2088, "ex 10")
D, h = dict(A=5, B=1, C=4), dict(A=1, B=11, C=6); dit([cout(o, D, h) for o in ("ABC", "ACB", "CAB")] == [131, 169, 143], "ex 11"); dit(cout("SCE", ATTENTE, SEUL) == 2088 and rang(ATTENTE, SEUL) == "SCE", "ex 12")
js = (V.parents[1] / "commun/essai-trois-projets.js").read_text(encoding="utf8"); T17 = "ABCDEFGHIJUVWXPQR"; num = lambda n: [int(v) for v in re.search(rf"{n} = \[([\d, ]+)\]", js)[1].split(",")]; dit(num("D") == [DU8[x] for x in T17] and num("R") == [BE8[x] for x in T17] and all(v in js for v in TACHES.values()), "données de l'essai interactif"); bilan()
