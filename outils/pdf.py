"""Compile les PDF d'un volume.   python outils/pdf.py STK
Pour chaque document, un dossier autonome est assemblé dans _travail/pdf/ : il se compile seul, avec quarto render."""
import shutil, subprocess, sys
from registre import *
from design import rayon
T = RACINE / "_travail" / "pdf"
DOCS = {"STK": [("chapitres/01-pourquoi-un-stock", "STK-01-NOT"), ("exercices/01-enonces", "STK-01-EXE"), ("exercices/01-corriges", "STK-01-COR"), ("chapitres/02-quantite-economique", "STK-02-NOT"), ("exercices/02-enonces", "STK-02-EXE"), ("exercices/02-corriges", "STK-02-COR"),
                ("chapitres/03-remises-ruptures-livraison", "STK-03-NOT"), ("exercices/03-enonces", "STK-03-EXE"), ("exercices/03-corriges", "STK-03-COR"),
                ("chapitres/04-point-de-commande", "STK-04-NOT"), ("exercices/04-enonces", "STK-04-EXE"), ("exercices/04-corriges", "STK-04-COR"),
                ("chapitres/05-classer-les-articles", "STK-05-NOT"), ("exercices/05-enonces", "STK-05-EXE"), ("exercices/05-corriges", "STK-05-COR"),
                ("chapitres/06-stock-de-securite", "STK-06-NOT"), ("exercices/06-enonces", "STK-06-EXE"), ("exercices/06-corriges", "STK-06-COR"),
                ("chapitres/07-vendeur-de-journaux", "STK-07-NOT"), ("exercices/07-enonces", "STK-07-EXE"), ("exercices/07-corriges", "STK-07-COR"),
                ("chapitres/08-suivi-continu-periodique", "STK-08-NOT"), ("exercices/08-enonces", "STK-08-EXE"), ("exercices/08-corriges", "STK-08-COR"),
                ("chapitres/09-plusieurs-produits", "STK-09-NOT"), ("exercices/09-enonces", "STK-09-EXE"), ("exercices/09-corriges", "STK-09-COR"),
                ("chapitres/10-juste-a-temps", "STK-10-NOT"), ("exercices/10-enonces", "STK-10-EXE"), ("exercices/10-corriges", "STK-10-COR")],
        "INT": [("chapitres/01-decider-sous-contraintes", "INT-01-NOT"), ("exercices/01-enonces", "INT-01-EXE"), ("exercices/01-corriges", "INT-01-COR"),
                ("chapitres/02-demarche", "INT-02-NOT"), ("exercices/02-enonces", "INT-02-EXE"), ("exercices/02-corriges", "INT-02-COR"),
                ("chapitres/03-variables-objectif-contraintes", "INT-03-NOT"), ("exercices/03-enonces", "INT-03-EXE"), ("exercices/03-corriges", "INT-03-COR"),
                ("chapitres/04-methode-graphique", "INT-04-NOT"), ("exercices/04-enonces", "INT-04-EXE"), ("exercices/04-corriges", "INT-04-COR"),
                ("chapitres/05-hasard-ou-certitude", "INT-05-NOT"), ("exercices/05-enonces", "INT-05-EXE"), ("exercices/05-corriges", "INT-05-COR"),
                ("chapitres/06-temps-et-entiers", "INT-06-NOT"), ("exercices/06-enonces", "INT-06-EXE"), ("exercices/06-corriges", "INT-06-COR"),
                ("chapitres/07-hypotheses-et-limites", "INT-07-NOT"), ("exercices/07-enonces", "INT-07-EXE"), ("exercices/07-corriges", "INT-07-COR"),
                ("chapitres/08-projet-complet", "INT-08-NOT"), ("exercices/08-enonces", "INT-08-EXE"), ("exercices/08-corriges", "INT-08-COR")],
        "LIN": [("chapitres/01-formuler", "LIN-01-NOT"), ("exercices/01-enonces", "LIN-01-EXE"), ("exercices/01-corriges", "LIN-01-COR"),
                ("chapitres/02-polyedres-et-sommets", "LIN-02-NOT"), ("exercices/02-enonces", "LIN-02-EXE"), ("exercices/02-corriges", "LIN-02-COR"),
                ("chapitres/03-simplexe", "LIN-03-NOT"), ("exercices/03-enonces", "LIN-03-EXE"), ("exercices/03-corriges", "LIN-03-COR"),
                ("chapitres/04-deux-phases", "LIN-04-NOT"), ("exercices/04-enonces", "LIN-04-EXE"), ("exercices/04-corriges", "LIN-04-COR"),
                ("chapitres/05-simplexe-revise", "LIN-05-NOT"), ("exercices/05-enonces", "LIN-05-EXE"), ("exercices/05-corriges", "LIN-05-COR"),
                ("chapitres/06-dualite", "LIN-06-NOT"), ("exercices/06-enonces", "LIN-06-EXE"), ("exercices/06-corriges", "LIN-06-COR"),
                ("chapitres/07-sensibilite", "LIN-07-NOT"), ("exercices/07-enonces", "LIN-07-EXE"), ("exercices/07-corriges", "LIN-07-COR"),
                ("chapitres/08-parametrique", "LIN-08-NOT"), ("exercices/08-enonces", "LIN-08-EXE"), ("exercices/08-corriges", "LIN-08-COR"),
                ("chapitres/09-etudes-de-cas", "LIN-09-NOT"), ("exercices/09-enonces", "LIN-09-EXE"), ("exercices/09-corriges", "LIN-09-COR")],
        "PRJ": [("chapitres/01-reseau", "PRJ-01-NOT"), ("exercices/01-enonces", "PRJ-01-EXE"), ("exercices/01-corriges", "PRJ-01-COR"),
                ("chapitres/02-dates", "PRJ-02-NOT"), ("exercices/02-enonces", "PRJ-02-EXE"), ("exercices/02-corriges", "PRJ-02-COR"),
                ("chapitres/03-marges", "PRJ-03-NOT"), ("exercices/03-enonces", "PRJ-03-EXE"), ("exercices/03-corriges", "PRJ-03-COR"),
                ("chapitres/04-pert", "PRJ-04-NOT"), ("exercices/04-enonces", "PRJ-04-EXE"), ("exercices/04-corriges", "PRJ-04-COR"),
                ("chapitres/05-accelerer", "PRJ-05-NOT"), ("exercices/05-enonces", "PRJ-05-EXE"), ("exercices/05-corriges", "PRJ-05-COR"),
                ("chapitres/06-temps-cout", "PRJ-06-NOT"), ("exercices/06-enonces", "PRJ-06-EXE"), ("exercices/06-corriges", "PRJ-06-COR"),
                ("chapitres/07-ressources", "PRJ-07-NOT"), ("exercices/07-enonces", "PRJ-07-EXE"), ("exercices/07-corriges", "PRJ-07-COR"),
                ("chapitres/08-projets", "PRJ-08-NOT"), ("exercices/08-enonces", "PRJ-08-EXE"), ("exercices/08-corriges", "PRJ-08-COR"),
                ("chapitres/09-portefeuille", "PRJ-09-NOT"), ("exercices/09-enonces", "PRJ-09-EXE"), ("exercices/09-corriges", "PRJ-09-COR")],
        "GRA": [("chapitres/01-graphe", "GRA-01-NOT"), ("exercices/01-enonces", "GRA-01-EXE"), ("exercices/01-corriges", "GRA-01-COR"),
                ("chapitres/02-arbre", "GRA-02-NOT"), ("exercices/02-enonces", "GRA-02-EXE"), ("exercices/02-corriges", "GRA-02-COR"),
                ("chapitres/03-chemins", "GRA-03-NOT"), ("exercices/03-enonces", "GRA-03-EXE"), ("exercices/03-corriges", "GRA-03-COR"),
                ("chapitres/04-flot", "GRA-04-NOT"), ("exercices/04-enonces", "GRA-04-EXE"), ("exercices/04-corriges", "GRA-04-COR"),
                ("chapitres/05-cout", "GRA-05-NOT"), ("exercices/05-enonces", "GRA-05-EXE"), ("exercices/05-corriges", "GRA-05-COR"),
                ("chapitres/06-transport", "GRA-06-NOT"), ("exercices/06-enonces", "GRA-06-EXE"), ("exercices/06-corriges", "GRA-06-COR"),
                ("chapitres/07-affectation", "GRA-07-NOT"), ("exercices/07-enonces", "GRA-07-EXE"), ("exercices/07-corriges", "GRA-07-COR"),
                ("chapitres/08-couplages", "GRA-08-NOT"), ("exercices/08-enonces", "GRA-08-EXE"), ("exercices/08-corriges", "GRA-08-COR")],
        "ENT": [("chapitres/01-binaires", "ENT-01-NOT"), ("exercices/01-enonces", "ENT-01-EXE"), ("exercices/01-corriges", "ENT-01-COR"),
                ("chapitres/02-relaxation", "ENT-02-NOT"), ("exercices/02-enonces", "ENT-02-EXE"), ("exercices/02-corriges", "ENT-02-COR"),
                ("chapitres/03-separation", "ENT-03-NOT"), ("exercices/03-enonces", "ENT-03-EXE"), ("exercices/03-corriges", "ENT-03-COR"),
                ("chapitres/04-coupes", "ENT-04-NOT"), ("exercices/04-enonces", "ENT-04-EXE"), ("exercices/04-corriges", "ENT-04-COR"),
                ("chapitres/05-separation-coupes", "ENT-05-NOT"), ("exercices/05-enonces", "ENT-05-EXE"), ("exercices/05-corriges", "ENT-05-COR"),
                ("chapitres/06-sac-a-dos", "ENT-06-NOT"), ("exercices/06-enonces", "ENT-06-EXE"), ("exercices/06-corriges", "ENT-06-COR"),
                ("chapitres/07-couvrir", "ENT-07-NOT"), ("exercices/07-enonces", "ENT-07-EXE"), ("exercices/07-corriges", "ENT-07-COR"),
                ("chapitres/08-localiser", "ENT-08-NOT"), ("exercices/08-enonces", "ENT-08-EXE"), ("exercices/08-corriges", "ENT-08-COR"),
                ("chapitres/09-mixtes", "ENT-09-NOT"), ("exercices/09-enonces", "ENT-09-EXE"), ("exercices/09-corriges", "ENT-09-COR"),
                ("chapitres/10-non-lineaires", "ENT-10-NOT"), ("exercices/10-enonces", "ENT-10-EXE"), ("exercices/10-corriges", "ENT-10-COR")],
        "NLN": [("chapitres/01-conditions", "NLN-01-NOT"), ("exercices/01-enonces", "NLN-01-EXE"), ("exercices/01-corriges", "NLN-01-COR"),
                ("chapitres/02-gradient", "NLN-02-NOT"), ("exercices/02-enonces", "NLN-02-EXE"), ("exercices/02-corriges", "NLN-02-COR"),
                ("chapitres/03-newton", "NLN-03-NOT"), ("exercices/03-enonces", "NLN-03-EXE"), ("exercices/03-corriges", "NLN-03-COR"),
                ("chapitres/04-quasi-newton", "NLN-04-NOT"), ("exercices/04-enonces", "NLN-04-EXE"), ("exercices/04-corriges", "NLN-04-COR"),
                ("chapitres/05-regions-de-confiance", "NLN-05-NOT"), ("exercices/05-enonces", "NLN-05-EXE"), ("exercices/05-corriges", "NLN-05-COR"),
                ("chapitres/06-coordonnees", "NLN-06-NOT"), ("exercices/06-enonces", "NLN-06-EXE"), ("exercices/06-corriges", "NLN-06-COR"),
                ("chapitres/07-kkt", "NLN-07-NOT"), ("exercices/07-enonces", "NLN-07-EXE"), ("exercices/07-corriges", "NLN-07-COR"),
                ("chapitres/08-penalites", "NLN-08-NOT"), ("exercices/08-enonces", "NLN-08-EXE"), ("exercices/08-corriges", "NLN-08-COR"),
                ("chapitres/09-barrieres", "NLN-09-NOT"), ("exercices/09-enonces", "NLN-09-EXE"), ("exercices/09-corriges", "NLN-09-COR"),
                ("chapitres/10-quadratique-successive", "NLN-10-NOT"), ("exercices/10-enonces", "NLN-10-EXE"), ("exercices/10-corriges", "NLN-10-COR")],
        "MCD": [("chapitres/01-poser", "MCD-01-NOT"), ("exercices/01-enonces", "MCD-01-EXE"), ("exercices/01-corriges", "MCD-01-COR")]}
def court(s): return s.replace("../../../", "").replace("../figures/", "figures/").replace("../exercices/", "")
def assembler(v, src, nom):
    d = T / nom; shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True); V_ = RACINE / "volumes" / v
    if src: (d / f"{nom}.qmd").write_text(court((V_ / f"{src}.qmd").read_text(encoding="utf8")), encoding="utf8")
    for i in (V_ / "exercices").glob("_*.qmd"): (d / i.name).write_text(court(i.read_text(encoding="utf8")), encoding="utf8")
    shutil.copytree(V_ / "figures" / "pdf", d / "figures" / "pdf")
    for f in ("commun/latex/pdf.yml", "commun/latex/entete.tex", "commun/filtres/optim.lua", "commun/apa.csl", "bibliographie/references.bib"):
        (d / f).parent.mkdir(parents=True, exist_ok=True); (d / f).write_text(court((RACINE / f).read_text(encoding="utf8")), encoding="utf8")
    habiller(v, d / "commun/latex/entete.tex"); shutil.copytree(RACINE / "commun/polices/pdf", d / "commun/polices/pdf"); return d
def habiller(v, f):
    """Ajoute à un fichier de style la couleur et le motif du rayon du volume, puis ceux de sa collection ou du volume, s'ils diffèrent de ceux de Gérer."""
    x = RACINE / "commun/latex" / f"rayon-{rayon(v)}.tex"
    for y in (x, RACINE / "commun/latex" / f"collection-{V[v]['collection']}.tex", RACINE / "commun/latex" / f"volume-{v}.tex"):
        if y.is_file(): f.write_text(f.read_text(encoding="utf8") + "\n" + y.read_text(encoding="utf8"), encoding="utf8")
def beamer(v, nom, sortie):
    """Une source, deux versions : claire et sombre."""
    d = assembler(v, None, nom); shutil.copy(RACINE / "commun/latex/optim-beamer.sty", d / "commun/latex"); habiller(v, d / "commun/latex/optim-beamer.sty"); shutil.copy(RACINE / "volumes" / v / "beamer" / f"{nom}.tex", d); mal = 0
    for m in ("clair", "sombre"):
        (d / f"{nom}-{m}.tex").write_text(("\\def\\OptimSombre{}\n" if m == "sombre" else "") + f"\\input{{{nom}.tex}}\n", encoding="utf8")
        for _ in range(2): r = subprocess.run(["lualatex", "-interaction=nonstopmode", "-halt-on-error", f"{nom}-{m}.tex"], cwd=d, capture_output=True, text=True, encoding="utf8", errors="replace")
        mal += r.returncode != 0; print(nom, m, "compilé" if not r.returncode else "ÉCHEC\n" + r.stdout[-1200:])
        if not r.returncode: shutil.copy(d / f"{nom}-{m}.pdf", sortie)
    return mal
def main():
    v = sys.argv[1]; sortie = RACINE / "telechargements"; sortie.mkdir(exist_ok=True); mal = 0
    for src, nom in DOCS[v]:
        d = assembler(v, src, nom)
        r = subprocess.run([shutil.which("quarto") or "quarto", "render", f"{nom}.qmd", "--to", "pdf"], cwd=d, capture_output=True, text=True, encoding="utf8", errors="replace")
        ok = (d / f"{nom}.pdf").is_file() and r.returncode == 0; mal += not ok; print(nom, "compilé" if ok else "ÉCHEC\n" + (r.stderr + r.stdout)[-1200:])
        if ok: shutil.copy(d / f"{nom}.pdf", sortie / f"{nom}.pdf")
    for x in sorted((RACINE / "volumes" / v / "beamer").glob("*.tex")): mal += beamer(v, x.stem, sortie)
    return mal
if __name__ == "__main__": sys.exit(main())
