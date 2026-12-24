"""Rejoue les codes du chapitre et recalcule les nombres du texte et des corrigés.   python volumes/STK/code/controler.py"""
import re, shutil, subprocess, sys
from math import sqrt, isclose
from pathlib import Path
V = Path(__file__).resolve().parents[1]; faux = 0
def dit(ok, m):
    global faux; faux += not ok; print("ok   " if ok else "FAUX ", m)
t = (V / "chapitres/02-quantite-economique.qmd").read_text(encoding="utf8")
blocs = re.findall(r"```(r|python)\n(.*?)```\s*::: \{\.sortie\}\n```\n(.*?)```", t, re.S)
for lang in ("r", "python"):
    L = [b for b in blocs if b[0] == lang]; sep = "=====\n"
    src = "".join((f'cat("{sep[:-1]}\\n")\n' if lang == "r" else f'print("{sep[:-1]}")\n') + b[1] for b in L)
    prog = ["Rscript", "-"] if lang == "r" else [sys.executable, "-"]
    if not shutil.which(prog[0]): print("absent :", prog[0]); continue
    s = subprocess.run(prog, input=src, capture_output=True, text=True).stdout.split(sep)[1:]
    for i, (b, r) in enumerate(zip(L, s), 1): dit([x.rstrip() for x in b[2].rstrip().splitlines()] == [x.rstrip() for x in r.rstrip().splitlines()], f"sortie {lang} {i}"); 
C = lambda q, D=1200, K=5000, h=300: D * K / q + h * q / 2; E = lambda D, K, h: sqrt(2 * K * D / h); f = lambda r: (r + 1 / r) / 2
def eg(a, b, m, tol=1e-9): dit(isclose(a, b, rel_tol=tol), f"{m} : {a:.6g}")
eg(E(1200, 5000, 300), 200, "magasin"); eg(C(200), 60000, "coût minimal"); eg((900**2 + 300**2) / 2400, 375, "lots inégaux"); eg(f(1.2), 1.0167, "erreur de 44 %", 1e-4); eg(f(sqrt(2)), 3 / (2 * sqrt(2)), "puissances de deux")
for r, s in ((.5, 25), (.8, 2.5), (.9, .6), (1.1, .5), (1.25, 2.5), (1.5, 8.3), (2, 25)): dit(round((f(r) - 1) * 100, 1) == s, f"surcoût en {r}")
eg(E(3600, 2000, 40), 600, "ex 1"); eg(C(600, 3600, 2000, 40), 24000, "ex 1 coût"); eg(E(900, 2500, 50), 300, "ex 2"); eg(C(300, 900, 2500, 50), 15000, "ex 2 coût"); eg(E(1200, 1250, 300), 100, "ex 3"); eg(C(100, 1200, 1250), 30000, "ex 3 coût")
eg(2 * 3000 * 2000 / 500**2, 48, "ex 5"); eg(E(2000, 3000, 75), 400, "ex 5 Q*"); eg(C(500, 2000, 3000, 75), 30750, "ex 5 coût"); eg(C(160), 61500, "ex 6"); eg(C(240), 61000, "ex 6"); eg((240000 - 120000) / 4800, 25, "ex 7"); eg(E(1200, 5000, 345), 186.5, "ex 8", 1e-3)
eg(6e6 / 120**2 - 150, 266.7, "ex 9", 1e-3); eg(sqrt(6e6 / 350), 130.9, "ex 9 S", 1e-3); eg(C(130) - C(131), 202.3, "ex 9 onzième", 1e-3); dit(C(129) - C(130) > 200 > C(131) - C(132), "ex 9 encadrement")
eg((6e6 / 6) ** (1 / 3), 100, "ex 10"); eg(C(1200 * 8 / 52), 60192, "ex 11", 1e-4); dit(C(1200 * 8 / 52) < C(1200 * 16 / 52), "ex 11 choix"); eg(sqrt(10800 / 480000), .15, "ex 12"); eg(sqrt(10800 * 480000), 72000, "ex 12 coût"); eg(sqrt(10800 * 360000) + sqrt(10800 * 120000), 98354, "ex 12 séparés", 1e-5)
print("TOUT EST JUSTE" if not faux else f"{faux} erreur(s)"); sys.exit(bool(faux))
