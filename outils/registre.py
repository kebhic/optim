"""Lit le registre. Tous les autres outils passent par ici."""
import tomllib
from pathlib import Path
RACINE = Path(__file__).resolve().parent.parent
def lire(nom):
    with open(RACINE / "registre" / f"{nom}.toml", "rb") as f:
        return tomllib.load(f)
S, F, E = lire("site"), lire("facettes"), lire("externes")
C = lire("collections"); RAY, COL = C["rayons"], {int(k): v for k, v in C["collections"].items()}
V, R, P = lire("volumes"), lire("ressources"), lire("parcours")
SUJ, GLO = lire("sujets")["sujets"], lire("glossaire")["termes"]
