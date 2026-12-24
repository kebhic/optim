"""Construit le site et l'envoie sur la branche gh-pages.   python outils/publier.py "message"
Les sources se déposent à part, sur main, avec git comme d'habitude."""
import shutil, subprocess, sys
from registre import RACINE, S
import construire
D = RACINE / "_travail_pages"
def git(*a, ou=D): return subprocess.run(["git", *a], cwd=ou, check=True, capture_output=True, text=True, encoding="utf8").stdout.strip()
def main():
    if construire.main(): return 1
    dep = git("remote", "get-url", "origin", ou=RACINE)
    if not (D / ".git").is_dir(): git("clone", "--depth", "1", "--branch", "gh-pages", dep, str(D), ou=RACINE)
    else: git("fetch", "origin", "gh-pages"); git("reset", "--hard", "FETCH_HEAD")
    for c in ("user.name", "user.email"): git("config", c, git("config", c, ou=RACINE))
    for x in D.iterdir():
        if x.name != ".git": shutil.rmtree(x) if x.is_dir() else x.unlink()
    shutil.copytree(RACINE / "_site", D, dirs_exist_ok=True); git("add", "-A")
    if not git("status", "--porcelain"): print("Rien de nouveau à publier."); return 0
    git("commit", "-m", sys.argv[1] if len(sys.argv) > 1 else "Mise à jour du site"); git("push", "origin", "HEAD:gh-pages")
    print("Envoyé. Le site se met à jour en quelques minutes :", S["adresse"]); return 0
if __name__ == "__main__": sys.exit(main())
