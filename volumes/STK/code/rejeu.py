"""Outils de contrôle : rejoue les codes d'un chapitre et compare les nombres."""
import re, shutil, subprocess, sys
from math import isclose
from pathlib import Path
V = Path(__file__).resolve().parents[1]; faux = 0
def dit(ok, m):
    global faux; faux += not ok; print("ok   " if ok else "FAUX ", m)
def eg(a, b, m, tol=1e-9): dit(isclose(a, b, rel_tol=tol), f"{m} : {a:.6g}")
def rejouer(source):
    t = (V / "chapitres" / source).read_text(encoding="utf8")
    blocs = re.findall(r"```(r|python)\n(.*?)```\s*::: \{\.sortie\}\n```\n(.*?)```", t, re.S)
    for lang in ("r", "python"):
        L = [b for b in blocs if b[0] == lang]; sep = "=====\n"
        src = "".join((f'cat("{sep[:-1]}\\n")\n' if lang == "r" else f'print("{sep[:-1]}")\n') + b[1] for b in L)
        prog = ["Rscript", "-"] if lang == "r" else [sys.executable, "-"]
        if not shutil.which(prog[0]): print("absent :", prog[0]); continue
        p = subprocess.run(prog, input=src, capture_output=True, text=True); s = p.stdout.split(sep)[1:]
        dit(len(s) == len(L) and not p.returncode, f"{len(L)} blocs {lang} exécutés {p.stderr[-300:]}")
        for i, (b, r) in enumerate(zip(L, s), 1):
            ok = [x.rstrip() for x in b[2].rstrip().splitlines()] == [x.rstrip() for x in r.rstrip().splitlines()]
            dit(ok, f"sortie {lang} {i}" + ("" if ok else "\n" + r))
def bilan(): print("TOUT EST JUSTE" if not faux else f"{faux} erreur(s)"); sys.exit(bool(faux))
