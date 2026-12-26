"""Compose le livre d'un volume et son recueil de corrigés, à partir des mêmes sources que les chapitres.   python outils/manuel.py STK"""
import re, shutil, subprocess, sys, unicodedata
from statistics import NormalDist
from pdf import assembler, court, DOCS
from registre import *
N = NormalDist(); vg = lambda x, k: f"{x:.{k}f}".replace(".", "{,}")
BRUT = lambda s: "```{=latex}\n" + s + "\n```\n"
# Entrées de l'index : terme affiché, et expression cherchée si elle diffère.
INDEX = {"STK": ["achat avant une hausse de prix|hausse de prix|avant une hausse", "stock en transit|en transit|en route", "budget", "classement ABC|classe(?:s|ment)? (?:\\*\\*)?ABC", "classement XYZ|classe(?:s|ment)? (?:\\*\\*)?XYZ", "coefficient de variation", "commandes groupées|un seul camion|même camion", "contrôle périodique", "courbe d'échange", "coût d'achat", "coût d'attente", "coût d'excès", "coût de commande", "coût de garde", "coût de manque", "coût de rupture", "couverture", "criticité", "Cauchy-Schwarz (inégalité de)|Cauchy-Schwarz", "délai", "demande différée", "demande pendant le délai", "dents de scie", "effet coup de fouet|coup de fouet", "étiquette|étiquettes", "juste-à-temps", "kanban", "Lagrange (multiplicateur de)|Lagrange|multiplicateur", "Little (loi de)|loi de Little", "livraison progressive", "loi normale", "manque moyen", "niveau de recomplètement", "part de la demande servie|part servie", "point de commande", "position de stock", "quantité économique de commande|quantité économique", "rapport critique", "remise par tranches", "remise uniforme", "réserve commune", "réserve stratégique", "rotation", "rupture", "stock de sécurité", "stock moyen", "suivi continu", "suivi périodique", "taux de service par cycle|taux de service", "vendeur de journaux", "vente perdue|ventes? perdues?", "blocage"],
         "LIN": ["algorithme du simplexe|algorithme du simplexe|le simplexe", "amende|amendes?", "base|solution de base|base", "base inverse|inverse de la base|inverse", "Bland (règle de)|règle de Bland", "certificat (prix qui donnent une limite)|prix à chaque ressource|donnent une limite", "compromis efficace|compromis efficaces?", "concave (courbe)|concave", "convexe (courbe ou ensemble)|convexe", "courbe de demande", "cycle|retrouve la base de départ|tourne en rond", "dual|dual|le dual", "dualité faible", "dualité forte", "échange de ressources|échanges?", "écart|variable d'écart|écarts?", "écarts complémentaires", "factorisation LU|factorisation", "Farkas (théorème de)|Farkas", "forme produit de l'inverse|forme produit", "forme standard", "gain net|gains? nets?", "génération de colonnes", "grand M", "heures supplémentaires", "inconnue artificielle|inconnues? artificielles?", "inconnue hors base|hors base", "intervalle d'un gain", "intervalle d'une ressource", "manque|ligne du manque|le manque", "marge|marges?", "mélange (note d'un)|note du mélange|note d'un mélange", "nombres entiers", "note pour le décideur|note de l'analyste|la note pour|une note", "offre de l'acheteur|offre acceptée|offres?", "paramètre|programme paramétrique|paramètre", "phases (deux)|deux phases", "pivot|pivots?", "plan dominé|dominé", "planning|plannings?", "point de rupture|points? de rupture", "polyèdre|polyèdres?", "prix fictif|prix fictifs?", "produit de deux variables", "quotient|quotients?", "quota", "recette|recettes?", "règle des 100 %", "simplexe dual", "simplexe révisé", "sommet|sommets?", "sommet dégénéré|dégénérée?", "stock", "surcoût", "surplus", "tableau du simplexe|tableau", "taxe|taxes?", "théorème fondamental", "variable sans signe|sans signe"],
         "PRJ": ["accélération|accélér(?:er|ation)", "antécédent|antécédents?", "budget|budgets?", "calendrier au plus tôt", "calendrier au plus tard", "calendrier permis", "cercle|cercles?", "charge", "chemin|chemins?", "chemin critique|chemins? critiques?", "convexe (fonction)|convexe", "coût d'attente", "coût direct, coût indirect|coûts? (?:in)?directs?", "coût par semaine", "coût total", "date promise|dates? promises?", "début au plus tard|débuts? au plus tard", "début au plus tôt|débuts? au plus tôt", "délai", "diagramme en barres|diagramme en barres|diagramme de Gantt|Gantt", "durée du projet", "durée optimiste, durée pessimiste|optimiste", "équipe", "garantie", "indépendantes (durées)|indépendantes?", "lien inutile|liens? inutiles?", "limite|limites?", "lissage de la charge|lisse(?:r)?|lissé", "liste (méthode de la)|liste", "loi normale", "marge libre|marges? libres?", "marge totale|marges? totales?", "NP-difficile", "ordre possible|ordres? possibles?", "partage de l'équipe|partage", "pénalité|pénalités?", "PERT", "plus urgente (règle de la)|la plus urgente", "portefeuille|portefeuilles?", "prime", "prix d'une condition", "programme linéaire", "projets liés|projets liés|dépendent les uns des autres", "rapport valeur sur coût|rapports?", "réseau", "retard|retards?", "retard (pire)|pire retard", "simulation", "Smith (règle de)|règle de Smith", "tableau des budgets", "tâche|tâches?", "tâche critique|tâches? critiques?", "tâche fictive|tâches? fictives?", "trois durées|trois durées|la plus probable", "variable 0 ou 1|0 ou 1", "variance", "travail total"],
         "GRA": ["affectation (problème d')|affectation", "agrandir un tuyau|agrandir", "arbre|arbres?", "arbre couvrant minimal|arbres? (?:couvrants? )?minima(?:l|ux)", "arc|arcs?", "arête|arêtes?", "Bellman-Ford (méthode de)|Bellman-Ford", "Berge (théorème de)|Berge", "biparti (graphe)|bipartis?", "capacité|capacités?", "centre|un centre|centre", "chaîne|chaînes?", "chemin améliorant|chemins? améliorants?", "circuit|circuits?", "circuit négatif|circuits? (?:de coût )?négatifs?", "coin nord-ouest", "connexe (graphe)|connexe", "couplage|couplages?", "couplage stable|stable", "coupe|coupes?", "coupe minimale|plus petites? coupes?|coupe minimale", "coût marginal", "couverture", "cycle|cycles?", "degré|degrés?", "dégénéré (plan)|dégénéré", "Dijkstra (méthode de)|Dijkstra", "distance|distances?", "écart|écarts?", "étiquette|étiquettes?", "eulérien (tour)|tour eulérien", "Floyd (méthode de)|Floyd", "flot|flots?", "flot à coût minimal|flot le moins cher|coût minimal", "flot maximal|flot maximal|plus grand flot", "Ford-Fulkerson (méthode de)|Ford-Fulkerson", "Gale et Shapley (méthode de)|Gale et Shapley", "gloutonne (règle)|gloutonne", "graphe|graphes?", "Hall (théorème de)|théorème de Hall|Hall", "hongroise (méthode)|méthode hongroise", "Kőnig (théorème de)|théorème de Kőnig|Kőnig", "Königsberg (ponts de)|Königsberg", "Kruskal (règle de)|Kruskal", "matrice d'adjacence|matrice", "médiane", "méthode des cycles", "moindre coût (règle du)|règle du moindre coût|moindre coût", "nombres entiers", "offre et demande|offre totale", "orienté (graphe)|orienté", "panne|pannes?", "paradoxe « plus pour moins »|plus pour moins|paradoxe", "pondéré (graphe)|pondéré", "postier chinois (problème du)|problème du postier chinois", "préférences|préférences?", "Prim (règle de)|règle de Prim", "prix dans un lieu|prix à l'eau|prix de l'eau", "programme linéaire", "réseau des restes", "sommet|sommets?", "tâche imaginaire", "trait|traits?", "transport (problème de)|(?:problème de )?transport", "ville ou usine imaginaire|(?:ville|usine) imaginaire", "voisin|voisins?"],
         "INT": ["additivité", "arrondi|arrondi(?:r|t)?", "certificat|certificats?", "contrainte", "contrainte oubliée", "convexe (ensemble)|convexe", "coût de lancement|lancements?", "déception", "demi-plan", "déterministe (modèle)|déterministe", "divisibilité", "domaine de validité", "domaine réalisable", "dualité", "dynamique (modèle)|modèle dynamique|dynamique", "équilibre (contrainte d')|équilibres?", "fonction objectif", "information parfaite|information parfaite|prévision parfaite", "linéaire (expression)|expression linéaire|linéaire", "marge", "méthode graphique", "moindres carrés", "nettoyage", "nombres entiers (programme en)|nombres entiers", "objectif", "perte", "pire cas", "plan possible|plans? possibles?", "prix d'une ressource|prix d'une ressource|prix du certificat|prix", "programmation dynamique", "programme linéaire", "proportion|proportion", "proportionnalité", "rapport (règle du)|règle (?:du rapport|des rapports)", "recherche opérationnelle", "regret", "scénario|scénarios?", "séparation et évaluation", "simplexe (algorithme du)|algorithme du simplexe|simplexe", "simulation", "solution optimale", "solution réalisable", "solveur|solveurs?", "sommet|sommets?", "statique (modèle)|statique", "stochastique (modèle)|stochastique", "transport (problème de)|problème de transport", "valeur de la solution stochastique", "variable de décision", "variable 0 ou 1|0 ou 1", "extrapoler|extrapol(?:er|ation)", "rapport d'une page"]}
def lire_doc(f):
    """Renvoie l'argument affiché de \\ouverture et le corps d'un document."""
    t = f.read_text(encoding="utf8"); _, tete, corps = t.split("---\n", 2)
    a = re.search(r"\\ouverture\{[^}]*\}\{((?:[^{}]|\{[^{}]*\})*)\}", tete)[1]; ti = re.search(r'title: "(.*)"', tete)[1]
    return ti, a, corps
def ids(t, n):
    """Un même nom peut servir dans deux chapitres : on ajoute le numéro du chapitre."""
    t = re.sub(r"\{#(?!refs)([\w-]+)", rf"{{#c{n}-\1", t); return re.sub(r"\]\(#([\w-]+)\)", rf"](#c{n}-\1)", t)
def lignes(t, f):
    """Applique f aux lignes de texte, hors code, formules, titres et attributs."""
    o, code, math = [], False, False
    for x in t.split("\n"):
        if x.startswith("```"): code = not code
        elif not code:
            m = x.count("$$") % 2; math ^= bool(m)
            if not (math or m or x.startswith(("#", ":::", "![", "$$"))): x = "".join(y if j % 2 else f(y) for j, y in enumerate(re.split(r"(\$[^$]*\$|`[^`]*`|\]\([^)]*\))", x)))
        o.append(x)
    return "\n".join(o)
def renvois(t, n):
    g = lambda k: f"[{k}](#chap-{k})" if int(k) != n else k
    t = lignes(t, lambda s: re.sub(r"\b([Ee]xercice) (\d+)(?!\d|\.\d| du volume)(?: du chapitre (\d+))?", lambda m: f"{m[1]}\u00a0{m[3] or n}.{m[2]}", s))
    return lignes(t, lambda s: re.sub(r"(?<!\bses )\b([Cc]hapitres?) (\d+)(?!\d| du volume)( (?:et|à) )?(\d+)?", lambda m: m[1] + "\u00a0" + g(m[2]) + (m[3] + g(m[4]) if m[3] and m[4] else (m[3] or "") + (m[4] or "")), s))
cle = lambda s: "".join(c for c in unicodedata.normalize("NFD", s.lower()) if not unicodedata.combining(c))
def indexer(t, v):
    """Pose une entrée d'index par chapitre, sur la définition du terme si elle est en gras, sinon à sa première apparition."""
    for x in sorted(INDEX[v], key=lambda x: x.partition("|")[0]):
        nom, _, e = x.partition("|"); e = f"(?:{e})" if e else re.escape(nom).replace(r"\ ", " "); gras = re.compile(rf"\*\*{e}s?\*\*"); simple = re.compile(rf"(?<![\w-]){e}s?(?![\w-])", re.I)
        if len(simple.findall(t)) < 2 and not gras.search(t): continue
        titre = re.compile(rf'^(::: [^\n]*titre="[^"\n]*{e}[^\n]*\n)(?=[A-ZÀ-Ý`])', re.I | re.M); tex = lambda s: s.replace("%", r"\%"); marque = rf"`\index{{{tex(cle(nom))}@{tex(nom)}}}`{{=latex}}"
        if not gras.search(t) and titre.search(t): t = titre.sub(lambda m: m[1] + marque, t, count=1); continue
        for motif in (gras, simple):
            fait = []
            def pose(s):
                if fait or s.lstrip().startswith("|"): return s
                m = motif.search(s)
                if not m: return s
                fait.append(1); return s[:m.end()] + marque + s[m.end():]
            u = lignes(t, pose)
            if fait: t = u; break
    return t
def tables(t):
    phi = "\\begin{center}\\footnotesize\\setlength{\\tabcolsep}{3.4pt}\\noindent\\hspace*{-\\etiq}\\begin{tabular}{@{}r" + "r" * 10 + "@{}}\\toprule $z$&" + "&".join(vg(j / 100, 2) for j in range(10)) + "\\\\\\midrule " + "".join(vg(a / 10, 1) + "&" + "&".join(vg(N.cdf(a / 10 + j / 100), 4) for j in range(10)) + "\\\\" + ("[1.4mm]" if a % 5 == 4 else "") for a in range(31)) + "\\bottomrule\\end{tabular}\\end{center}"
    P = (.5, .75, .8, .85, .9, .95, .975, .98, .99, .995, .999); q = "\\begin{center}\\footnotesize\\setlength{\\tabcolsep}{3pt}\\noindent\\hspace*{-\\etiq}\\begin{tabular}{@{}l" + "r" * len(P) + "@{}}\\toprule $p$&" + "&".join(vg(p, 3).rstrip("0") for p in P) + "\\\\\\midrule $z_p$&" + "&".join(vg(N.inv_cdf(p), 3) for p in P) + "\\\\\\bottomrule\\end{tabular}\\end{center}"
    G = lambda z: N.pdf(z) - z * (1 - N.cdf(z)); g = "\\begin{center}\\footnotesize\\begin{tabular}{@{}rr@{\\qquad}rr@{\\qquad}rr@{}}\\toprule " + "&".join(["$z$&$G(z)$"] * 3) + "\\\\\\midrule " + "".join("&".join(vg((a + 10 * k) / 10, 1) + "&" + vg(G((a + 10 * k) / 10), 4) for k in range(3)) + "\\\\" for a in range(10)) + "\\bottomrule\\end{tabular}\\end{center}"
    return t.replace("TABLE_PHI", BRUT(phi)).replace("TABLE_Q", BRUT(q)).replace("TABLE_G\n", BRUT(g) + "\n")
def glossaire(v):
    L = sorted((g for g in GLO if g["volume"] == v), key=lambda g: cle(g["fr"]))
    return BRUT("{\\small\\begin{longtable}{@{}>{\\raggedright}p{66mm}>{\\raggedright\\arraybackslash}p{62mm}@{}}\\toprule\\entetetable Français&\\entetetable Anglais\\\\\\midrule\\endhead\\bottomrule\\endfoot " + "".join(f"{g['fr']}&\\emph{{{g['en']}}}\\\\" for g in L).replace("%", "\\%") + "\\end{longtable}}")
def composer(v, genre):
    """genre : MAN pour le livre, COR pour le recueil des corrigés."""
    nom = f"{v}-{genre}"; r = R[nom]; V_ = RACINE / "volumes" / v; src = [s for s, n in DOCS[v] if n.endswith("NOT" if genre == "MAN" else "COR")]; o = []; DOCS_NOT = [s for s, k in DOCS[v] if k.endswith("NOT")]
    a, m, j = str(r.get("date", "2026-12-25")).split("-"); mois = "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split()[int(m) - 1]
    sous = V[v]["usage"] if genre == "MAN" else "Recueil des corrigés"
    mention = f"Version {r.get('version', '0.1')}, {mois} {a}. Version de travail, en cours de relecture.\\par\\medskip Volume de la bibliothèque OPTIM : \\url{{{S['adresse']}}}\\par\\medskip Textes et figures sous licence Creative Commons BY-NC-SA 4.0. Programmes sous licence MIT."
    o.append(BRUT(f"\\renewcommand{{\\optimtitre}}{{{V[v]['titre'] if genre == 'MAN' else 'Corrigés'}}}\\couverturelivre{{{V[v]['titre']}}}{{{sous}}}{{{mention}}}"))
    if genre == "MAN": o.append((V_ / "livre/avant.qmd").read_text(encoding="utf8"))
    else: o.append(BRUT("\\sommaire") + "\nCe recueil accompagne le livre *" + V[v]["titre"] + "*. Il garde la même numérotation : l'exercice 6.3 est le troisième du chapitre 6. Cherchez d'abord chaque exercice sans ce document. Les notations sont celles du livre.\n")
    for n, s in enumerate(src, 1):
        ti, aff, t = lire_doc(V_ / f"{s}.qmd"); ti = V[v]["chapitres"][n - 1]
        if genre == "MAN":
            t = re.sub(r"\{\{< include (\S+) >\}\}", lambda m: (V_ / "chapitres" / m[1]).resolve().read_text(encoding="utf8"), t)
            t = re.sub(r'^::: \{\.content-visible when-format="html"\}\n.*?^:::\n', "", t, flags=re.S | re.M); t = t.split("# Références {.unnumbered}")[0].replace("Les solutions détaillées sont dans un document séparé.", "")
            t = indexer(t, v)
        else: aff = lire_doc(V_ / f"{DOCS_NOT[n - 1]}.qmd")[1]; t = t.replace("Cherchez d'abord l'exercice sans ce document. Les notations sont celles du chapitre.", "")
        o.append(BRUT(f"\\chapitrelivre{{{n}}}{{{ti}}}{{{aff}}}") + f'\n::: {{.debut numero="{n}"}}\n:::\n\n' + renvois(ids(court(t), n), n))
    forme = lambda t: re.sub(r"(?m)^(.*\\dfrac.*)\\\\$", r"\1\\rule[-4.3mm]{0pt}{10.6mm}\\\\", t)
    if genre == "MAN": o.append(tables(forme((V_ / "livre/apres.qmd").read_text(encoding="utf8"))).replace("TABLE_GLO", glossaire(v)))
    d = assembler(v, None, nom); shutil.copy(RACINE / "commun/latex/livre.tex", d / "commun/latex")
    y = d / "commun/latex/pdf.yml"; y.write_text(y.read_text(encoding="utf8").replace("scrartcl", "scrbook").replace("[11pt]", "[11pt, oneside, openany]").replace("include-in-header: commun/latex/entete.tex", "include-in-header: [commun/latex/entete.tex, commun/latex/livre.tex]\n    top-level-division: section").replace("number-sections: true", "number-sections: " + ("true" if genre == "MAN" else "false")), encoding="utf8")
    (d / f"{nom}.qmd").write_text(f'---\ntitle: "{V[v]["titre"]}"\nauthor: "Hicham Kebieche"\nmetadata-files: [commun/latex/pdf.yml]\n---\n\n' + "\n".join(o), encoding="utf8")
    p = subprocess.run([shutil.which("quarto") or "quarto", "render", f"{nom}.qmd", "--to", "pdf"], cwd=d, capture_output=True, text=True, encoding="utf8", errors="replace"); ok = (d / f"{nom}.pdf").is_file() and p.returncode == 0
    print(nom, "compilé" if ok else "ÉCHEC\n" + (p.stderr + p.stdout)[-3000:])
    if ok: shutil.copy(d / f"{nom}.pdf", RACINE / "telechargements" / f"{nom}.pdf")
    return not ok
if __name__ == "__main__": sys.exit(sum(composer(sys.argv[1], g) for g in sys.argv[2:] or ("MAN", "COR")))
