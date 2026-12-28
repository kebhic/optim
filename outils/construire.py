"""Fabrique le site à partir du registre.   python outils/construire.py
Chaque langue est un projet Quarto séparé, écrit dans _travail/<langue>/, puis assemblé dans _site/."""
import html, json, re, shutil
from pathlib import Path
import subprocess, sys
from registre import *
from verifier import verifier
from design import *
T, SITE = RACINE / "_travail", RACINE / "_site"
h = html.escape
U = {  # textes d'interface
 "fr": dict(langue="Langue", chercher="Chercher", tous="Tous", collection="Collection", niveau="Niveau", type="Type", lang="Langue", statut="Statut", methode="Méthode", application="Application", effacer="Effacer les filtres", vol="Volume", aucun="Aucun document ne correspond. Effacez un filtre ou essayez un mot plus court.", resultats="résultats", enlangue="en français"),
 "en": dict(langue="Language", chercher="Search", tous="All", collection="Collection", niveau="Level", type="Type", lang="Language", statut="Status", methode="Method", application="Application", effacer="Clear filters", vol="Volume", aucun="No document matches. Clear a filter or try a shorter word.", resultats="results", enlangue="in French")}
EQ = {("fr", e["fr"]): e["en"] for e in S["equivalences"]} | {("en", e["en"]): e["fr"] for e in S["equivalences"]}
pages = []
def typo(s):
    """Espaces insécables et apostrophes du français."""
    s = re.sub(r"(?<=[\wÀ-ÿ»)*]) ([?!;:»])(?=[\s<&]|$)", "\u00a0\\1", s)
    return re.sub(r"(?<=[A-Za-zÀ-ÿ])(?:'|&#x27;)(?=[A-Za-zÀ-ÿ])", "’", s)
def adresse(l, p):
    d = F["langues"][l]["dossier"]; p = "" if p == "index" else p[:-5] + "/" if p.endswith("/index") else p + ".html"
    return S["adresse"] + (d + "/" if d else "") + p
def page(l, p, titre, desc, corps, classe="large", fil=(), plus=None):
    """Écrit une page. Le sélecteur mène à la page équivalente, sinon à l'accueil de l'autre langue."""
    prof = p.count("/"); a = "en" if l == "fr" else "fr"; eq = EQ.get((l, p))
    rac = "../" * prof; vers = (rac + "en/" if l == "fr" else rac + "../") + (eq or "index") + ".html"
    tete = "".join(f'<link rel="alternate" hreflang="{x}" href="{adresse(x, y)}">' for x, y in ((l, p), (a, eq))) if eq else ""
    sel = "".join(f'<li><span aria-current="true" lang="{x}">{x.upper()}</span></li>' if x == l else f'<li><a href="{vers}" lang="{x}" hreflang="{x}" title="{h(F["langues"][x][x])}">{x.upper()}</a></li>' for x in ("fr", "en"))
    f = T / l / (p + ".qmd"); f.parent.mkdir(parents=True, exist_ok=True)
    meta = {"title": titre, "description": desc, "body-classes": classe}
    if "large" in classe or classe == "accueil": meta["page-layout"] = "full"
    ari = f'<nav class="fil" aria-label="{"Fil d’Ariane" if l == "fr" else "Breadcrumb"}"><ol>' + "".join(f'<li><a href="{rac}{u}.html">{h(n)}</a></li>' for n, u in fil) + f'<li aria-current="page">{h(titre)}</li></ol></nav>' if fil else ""
    if plus: meta.update(plus)
    if tete: meta["include-in-header"] = {"text": tete}
    f.write_text("---\n" + json.dumps(meta, ensure_ascii=False) + "\n---\n\n```{=html}\n<nav class=\"langues\" aria-label=\"" + U[l]["langue"] + f"\"><ul>{sel}</ul></nav>{ari}<script defer src=\"{rac}_commun/site.js\"></script>\n```\n\n" + (typo(corps) if l == "fr" and not (plus or {}).get("chapitre") else corps) + "\n", encoding="utf8")
    pages.append((l, p))
tv = lambda k, l: V[k]["titre"] if l == "fr" else V[k]["titre_en"]
lib = lambda g, x, l: F[g][x][l]
def vol(k, r=""): return f"[{V[k]['titre']}]({r}volumes/{k.lower()}.qmd)"
def st(s, l="fr"): return f'<span class="st st-{s}">{h(F["statuts"][s][l])}</span>'
H = lambda s: "```{=html}\n" + s + "\n```\n"
def ext(x): return f"[{E[x]['titre']}]({E[x]['adresse']}) ({E[x]['site']})"
def documents(l):
    t = U[l]; items = []
    termes = {k: " ".join(g["fr"] + " " + g["en"] for g in GLO if g["volume"] == k) for k in V}
    entrees = [(k, None, v) for k, v in V.items()] + [(k, r, V[r["volume"]]) for k, r in R.items()]
    for k, r, v in entrees:
        c = r or v; vk = r["volume"] if r else k
        titre = r["titre"] if r else tv(k, l); ty = r["type"] if r else "VOL"
        lien = ("" if l == "fr" else "../") + (f"documents/{k.lower()}.html" if r and r["statut"] != "prevu" else f"volumes/{vk.lower()}.html")
        etiq = [t["vol"] if ty == "VOL" else lib("types", ty, l), lib("niveaux", v["niveau"], l), lib("langues", c["langue"], l)]
        x = " ".join([k, titre, v["titre"], v["titre_en"], v["usage"], *(r["motscles"] + [r["description"]] if r else [*v["chapitres"], termes[k]])]).lower()
        d = dict(collection=str(v["collection"]), niveau=v["niveau"], type=ty, lang=c["langue"], statut=c["statut"], methode=" ".join(v["methodes"]), application=" ".join(v["applications"]))
        items.append(f'<li class="doc r-{rayon(vk)}" ' + " ".join(f'data-{a}="{h(b)}"' for a, b in d.items()) + f' data-x="{h(x)}">{pic(rayon(vk))}<div><a href="{lien}"' + (f' hreflang="{c["langue"]}"' if l != c["langue"] else "") + f'>{h(titre)}</a> <span class="etiq">{h(", ".join(etiq))}</span></div>{st(c["statut"], l)}</li>')
    def choix(n, vals): return f'<label>{t[n]} <select id="{n}"><option value="">{t["tous"]}</option>' + "".join(f'<option value="{a}">{h(b)}</option>' for a, b in vals) + "</select></label>"
    g = lambda n: [(a, b[l]) for a, b in F[n].items()]
    f = "".join([choix("collection", [(str(k), c[l]) for k, c in COL.items()]), choix("niveau", g("niveaux")), choix("type", [("VOL", t["vol"])] + g("types")), choix("lang", g("langues")), choix("statut", g("statuts")), choix("methode", g("methodes")), choix("application", g("applications"))])
    return f'''```{{=html}}
<form id="filtres" role="search" hidden onsubmit="return false"><label>{t["chercher"]} <input id="q" type="search" autocomplete="off"></label>{f}<button type="reset">{t["effacer"]}</button></form>
<p id="nb" role="status" data-mot="{t["resultats"]}"></p><p id="vide" hidden>{t["aucun"]}</p>
<ul id="docs">{"".join(items)}</ul>
<script src="_commun/documents.js"></script>
```'''
def lien_doc(i, r): return f'<a href="../documents/{i.lower()}.html">{h(r["titre"])}</a>' if r["statut"] != "prevu" else h(r["titre"])
def etagere(vs, r=""): return '<ul class="etagere">' + "".join(f'<li><a href="{r}volumes/{k.lower()}.html">{couverture(k)}{st(V[k]["statut"])}</a></li>' for k in vs) + "</ul>"
def rayons(r=""):
    o = []
    for k, x in RAY.items():
        cs = ""
        for c in x["collections"]:
            vs = [v for v in V.values() if v["collection"] == c]; n = sum(v["statut"] == "disponible" for v in vs)
            cs += f'<li><a href="{r}{COL[c]["adresse"]}.html">{h(COL[c]["fr"])}</a><span class="vols" role="img" aria-label="{len(vs)} volume{"s" if len(vs) > 1 else ""}, {n} disponible{"s" if n > 1 else ""}">' + "".join(f'<i{" class=fait" if v["statut"] == "disponible" else " class=encours" if v["statut"] == "preparation" else ""}></i>' for v in vs) + "</span></li>"
        o.append(f'<li class="r-{k}" id="{k.lower()}"><h3>{pic(k)}{h(x["fr"])}</h3><p>{h(x["question"])}</p><ul>{cs}</ul></li>')
    return '<ul class="rayons">' + "".join(o) + "</ul>"
MOTS = dict(domaine="Plans réalisables", bois="Bois : x + 3y = 150", x="tables, x", y="chaises, y", opt="Optimum", plan="Fabriquez {x} tables et {y} chaises.", bord="Tous les plans du bord jaune se valent.", gain="Marge : {v}.", prix="Une heure de machine de plus rapporte {v}.", etape="Étape {n} : marge de {v}.")
def accueil():
    dix = ["STK", "INT", "LIN", "PRJ", "GRA", "ENT", "NLN", "MCD"]
    app = "".join(f'<li><a href="applications.html#{x}">{h(a["fr"])}</a><span class="n">{sum(x in v["applications"] for v in V.values())} volumes</span></li>' for x, a in F["applications"].items())
    log = "".join(f'<li><a href="volumes/{k.lower()}.html">{h(V[k]["titre"])}</a><span class="n">{h(n)}</span></li>' for k, n in (("LOP", "Pyomo, CVXPY, OR-Tools"), ("LOR", "ompr, CVXR, nloptr"), ("LJU", "JuMP, solveurs libres")))
    fmt = "".join(f'<div><dt>{luc(r)}{a}</dt><dd>{b}</dd></div>' for r, a, b in (("book-open", "Livres", "Théorie démontrée, calcul à la main, puis code."), ("presentation", "Beamer", "Des exposés courts, en version claire et sombre."), ("circle-play", "Animations", "Une idée à la fois, construite pas à pas."), ("pencil-line", "Exercices", "Énoncés et corrigés dans des fichiers séparés.")))
    n = sum(len(v["chapitres"]) for v in V.values()); d = sum(v["statut"] == "disponible" for v in V.values())
    page("fr", "index", "OPTIM", S["description"]["fr"], H(f'''<section class="hero"><svg id="plan" class="plan" role="img" aria-label="Un atelier fabrique des tables et des chaises. Le domaine réalisable est un polygone à cinq sommets ; le meilleur plan est l'un d'eux." data-mots="{h(json.dumps(MOTS, ensure_ascii=False))}"></svg>
<div class="hero-t"><h1>La bibliothèque des décisions optimales</h1><p>Recherche opérationnelle et optimisation, de la licence à la recherche : modéliser un problème, le résoudre, puis décider.</p>
<form class="cherche" action="documents.html" role="search"><input class="champ" type="search" name="mot" id="q0" aria-label="Chercher un document ou une notion" placeholder="simplexe, stock, chemin critique"><button class="bt bt-1">Chercher</button></form></div></section>
<section class="reglages vide-js" hidden aria-label="Réglages de l'atelier"><label for="p1">Marge d'une table : <output id="v1">40</output><input type="range" id="p1" min="5" max="60" step="5" value="40"></label><label for="p2">Marge d'une chaise : <output id="v2">30</output><input type="range" id="p2" min="5" max="60" step="5" value="30"></label><p id="lecture" aria-live="polite"></p><button class="bt" id="simplexe" type="button">Suivre le simplexe</button></section>
<section class="bande"><h2>Six questions, <span style="white-space:nowrap">dix-sept</span> collections</h2><p>Chaque rectangle est un volume. Il se remplit à moitié pendant l’écriture, puis entièrement à la parution.</p>{rayons("collections/")}</section>
<section class="bande gris"><h2>Les premiers livres</h2><p>Gestion des stocks ouvre la série. Ses dix chapitres se lisent en ligne, et le livre complet se télécharge, en version de travail. L'<a href="documents/int-man.html">introduction à la recherche opérationnelle</a> est complète aussi, en version de travail. La <a href="documents/lin-man.html">programmation linéaire</a>, la <a href="documents/prj-man.html">gestion de projet</a>, le livre <a href="documents/gra-man.html">Graphes, flots et réseaux</a>, la <a href="documents/ent-man.html">programmation en nombres entiers</a> et l'<a href="documents/nln-man.html">optimisation non linéaire</a> le sont également. Le volume sur l'aide multicritère à la décision est commencé : <a href="lire/mcd/01-poser.html">lire le chapitre 1</a>.</p><p><a class="bt bt-1" href="lire/stk/01-pourquoi-un-stock.html">Commencer par le chapitre 1</a> <a class="bt" href="documents/stk-man.html">Le livre complet</a></p>{etagere(dix)}</section>
<section class="bande"><h2>Quatre façons d'étudier</h2><p>Un même chapitre existe sous plusieurs formes, reliées entre elles.</p><dl class="formats">{fmt}</dl></section>
<section class="bande gris"><div class="deux"><div><h2>Par domaine d'application</h2><ul class="liste">{app}</ul></div><div><h2>Par logiciel</h2><ul class="liste">{log}</ul><h2 style="margin-top:2.5rem">Où en est la bibliothèque</h2><ul class="liste"><li><span>Volumes disponibles</span><span class="n">{d} sur {len(V)}</span></li><li><span>Chapitres au programme</span><span class="n">{n}</span></li><li><a href="sujets.html">Sujets dans l'index</a><span class="n">{len({s["nom"] for s in SUJ})}</span></li><li><a href="glossaire.html">Termes du glossaire</a><span class="n">{len(GLO)}</span></li><li><a href="bibliographie.html">Bibliographie contrôlée</a><span class="n">{(RACINE / "bibliographie/references.bib").read_text(encoding="utf8").count("@") - 0} références</span></li></ul></div></div></section>
<script src="_commun/accueil.js"></script>'''), classe="accueil")
def francais():
    l = "fr"
    accueil()
    o = ["Chaque collection appartient à un rayon.", ""]
    for k, r in RAY.items():
        o += [f"## {r['fr']} {{#{k.lower()}}}", "", r["question"], ""] + [f"- [{COL[c]['fr']}]({COL[c]['adresse']}.qmd) ({sum(v['collection'] == c for v in V.values())} vol.)" for c in r["collections"]] + [""]
    page(l, "collections/index", "Collections", "Les dix-sept collections, rangées en six rayons.", H(rayons()))
    for n, c in COL.items():
        vs = [k for k, v in V.items() if v["collection"] == n]
        o = [H(etagere(vs, '../'))]
        o += ["", "## Sujets de cette collection", ""]
        for s in sorted((s for s in SUJ if s["collection"] == n), key=lambda s: s["nom"]):
            ou = f"[{V[s['volume']]['titre']}, chapitre {s['chapitre']}](../volumes/{s['volume'].lower()}.qmd)" if s["volume"] in V else ext(s["volume"]) + (", prévu" if E[s["volume"]]["etat"] != "disponible" else "")
            o.append(f"- {s['nom']} : {ou}")
        page(l, f"collections/{c['adresse']}", c["fr"], f"Volumes et sujets de la collection {c['fr']}.", "\n".join(o), fil=[("Collections", "collections/index")])
    for k, v in V.items():
        c = COL[v["collection"]]; suite = [q for q, w in V.items() if k in w["prerequis"]]; docs = [(i, r) for i, r in R.items() if r["volume"] == k]
        pre = "<br>".join([f'<a href="{p.lower()}.html">{h(V[p]["titre"])}</a>' for p in v["prerequis"]] + [f'<a href="{E[x]["adresse"]}">{h(E[x]["titre"])}</a> ({h(E[x]["site"])})' for x in v["externes"]]) or "Aucun"
        faits = [("Statut", st(v["statut"])), ("Niveau indicatif", lib("niveaux", v["niveau"], l)), ("Avant de lire", pre), ("Usages", h(v["usage"])), ("Méthodes", ", ".join(lib("methodes", x, l) for x in v["methodes"])), ("Applications", ", ".join(lib("applications", x, l) for x in v["applications"])), ("Langue", lib("langues", v["langue"], l)), ("Code", k)]
        o = [H(f'<div class="fiche">{couverture(k)}<dl>' + "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in faits) + "</dl></div>"), "## Chapitres", "", H('<ol class="chap">' + "".join(f'<li><a href="../{LUS[k, j][1]}.html">{h(x)}</a></li>' if (k, j) in LUS else f"<li>{h(x)}</li>" for j, x in enumerate(v["chapitres"], 1)) + "</ol>")]
        if docs: o += ["", "## Documents", "", H('<ul class="liste">' + "".join(f'<li><span>{lien_doc(i, r)}<span class="etiq">{lib("types", r["type"], l)}, {lib("langues", r["langue"], l)}</span></span>{st(r["statut"])}</li>' for i, r in docs) + "</ul>")]
        if suite: o += ["", "## Pour continuer", "", H(etagere(suite, "../"))]
        page(l, f"volumes/{k.lower()}", v["titre"], f"{v['usage']}.", "\n".join(o), fil=[("Collections", "collections/index"), (c["fr"], "collections/" + c["adresse"])])
    page(l, "parcours", "Parcours", "Des chemins de lecture selon le métier.", "\n".join(sum([[f"## {p['fr']}", ""] + [H(etagere(p["volumes"]))] for p in P.values()], [])))
    page(l, "applications", "Applications", "Les volumes, classés par domaine d'usage.", "\n".join(sum([[f"## {a['fr']} {{#{x}}}", ""] + [f"- {vol(k)} : {v['usage'][0].lower() + v['usage'][1:]}" for k, v in V.items() if x in v["applications"]] + [""] for x, a in F["applications"].items()], [])))
    page(l, "logiciels", "Logiciels", "Python, R, Julia et solveurs libres.", "\n".join(sum([[f"## {V[k]['titre']}", "", f"{vol(k)}", ""] + [f"- {t}" for t in V[k]["chapitres"]] + [""] for k in ("LOP", "LOR", "LJU")], [])))
    page(l, "documents", "Documents", "Livres, exposés, exercices et animations, avec filtres.", documents(l))
    noms = {}
    for s in SUJ: noms.setdefault(s["nom"], s)
    page(l, "sujets", "Index des sujets", "Tous les sujets, de A à Z.", "\n".join("- " + n + " : " + (f"[{V[s['volume']]['titre']}, chapitre {s['chapitre']}](volumes/{s['volume'].lower()}.qmd)" if s["volume"] in V else ext(s["volume"])) for n, s in sorted(noms.items(), key=lambda x: x[0].lower())))
    page(l, "glossaire", "Glossaire", "Les termes en français et en anglais.", "\n".join(["| Français | Anglais | Volume |", "|:--|:--|:--|"] + [f"| {g['fr']} | [{g['en']}]{{lang=en}} | {vol(g['volume'])} |" for g in sorted(GLO, key=lambda g: g["fr"])]))
    page(l, "bibliographie", "Bibliographie", "Les références citées dans les volumes, après contrôle de leur notice.", "Les titres restent dans leur langue d’origine.\n\n::: {#refs}\n:::", classe="large lecture", plus={"chapitre": "", "nocite": "@*", "bibliography": "_commun/references.bib", "csl": "_commun/apa.csl"})
    n = {s: sum(v["statut"] == s for v in V.values()) for s in F["statuts"]}
    page(l, "projet/index", "Le projet", "Ce qu'est OPTIM et qui le fait.", f"{S['description'][l]}\n\n{S['auteur']}, {S['affiliation'][l]}.\n\n- [Avancement](avancement.qmd)\n- [Règles éditoriales](regles.qmd)\n- [Identité visuelle](identite.qmd)\n- [Sources du site]({S['depot']})")
    page(l, "projet/avancement", "Avancement", "Où en est chaque volume.", "\n".join(["| Statut | Volumes |", "|:--|--:|"] + [f"| {lib('statuts', s, l)} | {x} |" for s, x in n.items()] + ["", "## Documents ouverts à la relecture", "", H('<ul class="liste">' + "".join(f'<li><span><a href="../documents/{i.lower()}.html">{h(r["titre"])}</a><span class="etiq">{lib("types", r["type"], l)}, version {r["version"]}</span></span>{st(r["statut"])}</li>' for i, r in R.items() if r["statut"] != "prevu") + "</ul>")]))
    page(l, "projet/regles", "Règles éditoriales", "Comment un document est écrit et contrôlé.", "- Le problème d'abord, puis la théorie, le calcul à la main et enfin le code.\n- Un théorème est démontré à un seul endroit ; ailleurs, un lien y mène.\n- Les nombres des exemples sont fictifs, sauf mention d'une source.\n- Une référence est citée après contrôle de sa notice.\n- Un document prévu n'est jamais présenté comme disponible.")
    page(l, "404", "Page introuvable", "Cette adresse ne mène à rien.", f"Cette adresse ne mène à aucune page. [Revenir à l'accueil]({S['adresse']}) ou [chercher un document]({S['adresse']}documents.html).")
    from identite import corps
    page(l, "projet/identite", "Identité visuelle", "Couleurs, lettres et composants d’OPTIM.", corps(), classe="large lecture", fil=[("Le projet", "projet/index")])
# Chapitres écrits : volume, numéro -> (source, adresse)
LUS = {("STK", 1): ("chapitres/01-pourquoi-un-stock.qmd", "lire/stk/01-pourquoi-un-stock"),
       ("STK", 2): ("chapitres/02-quantite-economique.qmd", "lire/stk/02-quantite-economique"),
       ("STK", 3): ("chapitres/03-remises-ruptures-livraison.qmd", "lire/stk/03-remises-ruptures-livraison"),
       ("STK", 4): ("chapitres/04-point-de-commande.qmd", "lire/stk/04-point-de-commande"),
       ("STK", 5): ("chapitres/05-classer-les-articles.qmd", "lire/stk/05-classer-les-articles"),
       ("STK", 6): ("chapitres/06-stock-de-securite.qmd", "lire/stk/06-stock-de-securite"),
       ("STK", 7): ("chapitres/07-vendeur-de-journaux.qmd", "lire/stk/07-vendeur-de-journaux"),
       ("STK", 8): ("chapitres/08-suivi-continu-periodique.qmd", "lire/stk/08-suivi-continu-periodique"),
       ("STK", 9): ("chapitres/09-plusieurs-produits.qmd", "lire/stk/09-plusieurs-produits"),
       ("STK", 10): ("chapitres/10-juste-a-temps.qmd", "lire/stk/10-juste-a-temps"),
       ("INT", 1): ("chapitres/01-decider-sous-contraintes.qmd", "lire/int/01-decider-sous-contraintes"),
       ("INT", 2): ("chapitres/02-demarche.qmd", "lire/int/02-demarche"),
       ("INT", 3): ("chapitres/03-variables-objectif-contraintes.qmd", "lire/int/03-variables-objectif-contraintes"),
       ("INT", 4): ("chapitres/04-methode-graphique.qmd", "lire/int/04-methode-graphique"),
       ("INT", 5): ("chapitres/05-hasard-ou-certitude.qmd", "lire/int/05-hasard-ou-certitude"),
       ("INT", 6): ("chapitres/06-temps-et-entiers.qmd", "lire/int/06-temps-et-entiers"),
       ("INT", 7): ("chapitres/07-hypotheses-et-limites.qmd", "lire/int/07-hypotheses-et-limites"),
       ("INT", 8): ("chapitres/08-projet-complet.qmd", "lire/int/08-projet-complet"),
       ("LIN", 1): ("chapitres/01-formuler.qmd", "lire/lin/01-formuler"),
       ("LIN", 2): ("chapitres/02-polyedres-et-sommets.qmd", "lire/lin/02-polyedres-et-sommets"),
       ("LIN", 3): ("chapitres/03-simplexe.qmd", "lire/lin/03-simplexe"),
       ("LIN", 4): ("chapitres/04-deux-phases.qmd", "lire/lin/04-deux-phases"),
       ("LIN", 5): ("chapitres/05-simplexe-revise.qmd", "lire/lin/05-simplexe-revise"),
       ("LIN", 6): ("chapitres/06-dualite.qmd", "lire/lin/06-dualite"),
       ("LIN", 7): ("chapitres/07-sensibilite.qmd", "lire/lin/07-sensibilite"),
       ("LIN", 8): ("chapitres/08-parametrique.qmd", "lire/lin/08-parametrique"),
       ("LIN", 9): ("chapitres/09-etudes-de-cas.qmd", "lire/lin/09-etudes-de-cas"),
       ("PRJ", 1): ("chapitres/01-reseau.qmd", "lire/prj/01-reseau"),
       ("PRJ", 2): ("chapitres/02-dates.qmd", "lire/prj/02-dates"),
       ("PRJ", 3): ("chapitres/03-marges.qmd", "lire/prj/03-marges"),
       ("PRJ", 4): ("chapitres/04-pert.qmd", "lire/prj/04-pert"),
       ("PRJ", 5): ("chapitres/05-accelerer.qmd", "lire/prj/05-accelerer"),
       ("PRJ", 6): ("chapitres/06-temps-cout.qmd", "lire/prj/06-temps-cout"),
       ("PRJ", 7): ("chapitres/07-ressources.qmd", "lire/prj/07-ressources"),
       ("PRJ", 8): ("chapitres/08-projets.qmd", "lire/prj/08-projets"),
       ("PRJ", 9): ("chapitres/09-portefeuille.qmd", "lire/prj/09-portefeuille"),
       ("GRA", 1): ("chapitres/01-graphe.qmd", "lire/gra/01-graphe"),
       ("GRA", 2): ("chapitres/02-arbre.qmd", "lire/gra/02-arbre"),
       ("GRA", 3): ("chapitres/03-chemins.qmd", "lire/gra/03-chemins"),
       ("GRA", 4): ("chapitres/04-flot.qmd", "lire/gra/04-flot"),
       ("GRA", 5): ("chapitres/05-cout.qmd", "lire/gra/05-cout"),
       ("GRA", 6): ("chapitres/06-transport.qmd", "lire/gra/06-transport"),
       ("GRA", 7): ("chapitres/07-affectation.qmd", "lire/gra/07-affectation"),
       ("GRA", 8): ("chapitres/08-couplages.qmd", "lire/gra/08-couplages"),
       ("ENT", 1): ("chapitres/01-binaires.qmd", "lire/ent/01-binaires"),
       ("ENT", 2): ("chapitres/02-relaxation.qmd", "lire/ent/02-relaxation"),
       ("ENT", 3): ("chapitres/03-separation.qmd", "lire/ent/03-separation"),
       ("ENT", 4): ("chapitres/04-coupes.qmd", "lire/ent/04-coupes"),
       ("ENT", 5): ("chapitres/05-separation-coupes.qmd", "lire/ent/05-separation-coupes"),
       ("ENT", 6): ("chapitres/06-sac-a-dos.qmd", "lire/ent/06-sac-a-dos"),
       ("ENT", 7): ("chapitres/07-couvrir.qmd", "lire/ent/07-couvrir"),
       ("ENT", 8): ("chapitres/08-localiser.qmd", "lire/ent/08-localiser"),
       ("ENT", 9): ("chapitres/09-mixtes.qmd", "lire/ent/09-mixtes"),
       ("ENT", 10): ("chapitres/10-non-lineaires.qmd", "lire/ent/10-non-lineaires"),
       ("NLN", 1): ("chapitres/01-conditions.qmd", "lire/nln/01-conditions"),
       ("NLN", 2): ("chapitres/02-gradient.qmd", "lire/nln/02-gradient"),
       ("NLN", 3): ("chapitres/03-newton.qmd", "lire/nln/03-newton"),
       ("NLN", 4): ("chapitres/04-quasi-newton.qmd", "lire/nln/04-quasi-newton"),
       ("NLN", 5): ("chapitres/05-regions-de-confiance.qmd", "lire/nln/05-regions-de-confiance"),
       ("NLN", 6): ("chapitres/06-coordonnees.qmd", "lire/nln/06-coordonnees"),
       ("NLN", 7): ("chapitres/07-kkt.qmd", "lire/nln/07-kkt"),
       ("NLN", 8): ("chapitres/08-penalites.qmd", "lire/nln/08-penalites"),
       ("NLN", 9): ("chapitres/09-barrieres.qmd", "lire/nln/09-barrieres"),
       ("NLN", 10): ("chapitres/10-quadratique-successive.qmd", "lire/nln/10-quadratique-successive"),
       ("MCD", 1): ("chapitres/01-poser.qmd", "lire/mcd/01-poser")}
def texte(v, src):
    """Corps d'un fichier de volume, avec ses inclusions et des chemins valables sur le site."""
    s = (RACINE / "volumes" / v / src).read_text(encoding="utf8"); s = re.sub(r"\A---\n.*?\n---\n", "", s, flags=re.S)
    s = re.sub(r"\{\{< include (\S+) >\}\}", lambda m: ((RACINE / "volumes" / v / src).parent / m[1]).read_text(encoding="utf8"), s)
    return s.replace("../figures/", "figures/")
def lecture():
    l = "fr"
    for (v, n), (src, adr) in LUS.items():
        d = T / l / Path(adr).parent; (d / "figures").mkdir(parents=True, exist_ok=True)
        for f in (RACINE / "volumes" / v / "figures").glob("*.svg"): shutil.copy(f, d / "figures")
        docs = [(i, r) for i, r in R.items() if r["volume"] == v and r.get("chapitre") == n and r["statut"] in ("disponible", "revision") and r["type"] != "NOT"]
        c = V[v]["chapitres"]; barre = H('<div class="autour"><a class="bt bt-1" href="../../telechargements/%s-%02d-NOT.pdf">Télécharger le PDF</a>' % (v, n) + "".join(f'<a href="../../documents/{i.lower()}.html">{lib("types", r["type"], l)}</a>' for i, r in docs) + "</div>")
        t = texte(v, src).replace("Les solutions détaillées sont dans un document séparé.", f"Les solutions détaillées sont dans [un document séparé](../../documents/{v.lower()}-{n:02d}-cor.qmd).")
        t = t.replace("# Références {.unnumbered}", "# Références")
        v1 = lambda i, a: f'<div><span>{a}</span><a href="{Path(LUS[v, i + 1][1]).name}.html">{h(c[i])}</a></div>' if (v, i + 1) in LUS else f'<div><span>{a}</span>{h(c[i])}, prévu</div>' if 0 <= i < len(c) else ""
        fin = H(f'<nav class="suite" aria-label="Chapitres voisins">{v1(n - 2, "Chapitre précédent")}{v1(n, "Chapitre suivant")}</nav>')
        page(l, adr, c[n - 1], f"{V[v]['titre']}, chapitre {n}.", barre + "\n" + t + "\n\n" + fin, classe="chapitre lecture", fil=[(V[v]["titre"], f"volumes/{v.lower()}")], plus={"chapitre": n, "toc": True, "toc-title": "Dans ce chapitre", "toc-depth": 2, "bibliography": "../../_commun/references.bib", "csl": "../../_commun/apa.csl", "link-citations": True})
def fiches():
    l = "fr"
    for i, r in R.items():
        if r["statut"] == "prevu": continue
        v, n, k = r["volume"], r.get("chapitre"), i.lower(); D_ = "../telechargements/"
        fs = r["fichiers"]; nom = lambda f: Path(f).name; ko = lambda f: f"{(RACINE / f).stat().st_size / 1e6:.1f} Mo".replace(".", ",") if (RACINE / f).stat().st_size > 2e5 else f"{max(1, round((RACINE / f).stat().st_size / 1024))} Ko"
        bouton = {"BEA": ["PDF, version claire", "PDF, version sombre"], "ANI": ["Télécharger la vidéo"], "COD": ["Code R", "Code Python"]}.get(r["type"], ["Télécharger le PDF"])
        o = ['<div class="autour">' + "".join(f'<a class="bt{" bt-1" if j == 0 else ""}" href="{D_}{nom(f)}">{b} ({ko(f)})</a>' for j, (f, b) in enumerate(zip(fs, bouton))) + "</div>"]
        if r["type"] == "ANI": o += [f'<video class="film" controls preload="metadata" poster="{D_}{i}.webp" src="{D_}{nom(fs[0])}"><a href="{D_}{nom(fs[0])}">Voir la vidéo</a></video>']
        if r["type"] == "BEA": o += ['<ol class="diapos">' + "".join(f'<li><a href="{D_}{nom(fs[0])}#page={j}"><img src="{D_}{f.name}" alt="Diapositive {j}" loading="lazy" width="640" height="360"></a></li>' for j, f in enumerate(sorted((RACINE / "telechargements").glob(f"{i}-[0-9]*.webp")), 1)) + "</ol>"]
        corps = H("".join(o))
        if r["type"] == "ANI": corps += "\n" + (RACINE / "volumes" / v / "animation" / f"{i}.md").read_text(encoding="utf8")
        if r["type"] == "MAN": corps += f"\nLe livre réunit les chapitres du volume. Il ajoute les notations, {r.get('annexes', 'un formulaire')}, un glossaire français-anglais, une bibliographie et un index. Chaque chapitre se lit aussi en ligne.\n\n## Chapitres\n\n" + H('<ol class="chap">' + "".join(f'<li><a href="../{LUS[v, j][1]}.html">{h(x)}</a></li>' if (v, j) in LUS else f"<li>{h(x)}</li>" for j, x in enumerate(V[v]["chapitres"], 1)) + "</ol>") + (f"\nLes solutions des exercices sont dans un [recueil séparé]({v.lower()}-cor.qmd).\n" if f"{v}-COR" in R else "")
        if r["type"] == "COR" and not n: corps += f"\nLes exercices gardent la numérotation du [livre]({v.lower()}-man.qmd) : l'exercice 6.3 est le troisième du chapitre 6.\n"
        if r["type"] in ("EXE", "COR") and n:
            e = texte(v, "exercices/%02d-%s.qmd" % (n, "enonces" if r["type"] == "EXE" else "corriges")); g = T / l / "documents" / f"figures-{v}"
            for f in set(re.findall(r"\]\(figures/([\w-]+\.svg)\)", e)): g.mkdir(parents=True, exist_ok=True); shutil.copy(RACINE / "volumes" / v / "figures" / f, g)
            corps += "\n" + e.replace("](figures/", f"](figures-{v}/")
        if r["type"] == "COD": corps += "\n" + "\n".join(f"## {b}\n\n```{x}\n{(RACINE / f).read_text(encoding='utf8').split(chr(10), 2)[2]}```\n" for f, b, x in zip(fs, ("Avec R", "Avec Python"), ("r", "python")))
        faits = [("Type", lib("types", r["type"], l)), ("Statut", st(r["statut"])), ("Niveau indicatif", lib("niveaux", V[v]["niveau"], l)), ("Langue", lib("langues", r["langue"], l)), ("Version", f"{r['version']}, {r['date'].strftime('%d/%m/%Y')}"), ("Contrôles faits", ", ".join(r["controles"])), ("Relecture par l'auteur", "faite" if r["statut"] == "disponible" else "à faire"), ("Identifiant", i)]
        if (v, n) in LUS: faits.insert(0, ("Chapitre", f'<a href="../{LUS[v, n][1]}.html">{h(V[v]["chapitres"][n - 1])}</a>'))
        corps += "\n\n" + H('<h2 class="petit">À propos de ce document</h2><dl class="faits">' + "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in faits) + "</dl>")
        page(l, f"documents/{k}", r["titre"], r["description"], corps, classe="large lecture", fil=[("Documents", "documents"), (V[v]["titre"], f"volumes/{v.lower()}")], plus={"chapitre": n} if n else None)
def anglais():
    l = "en"
    page(l, "index", "OPTIM", S["description"][l], "\n".join([S["description"][l], "", "The library is written in French first. Titles are translated here so that you can find your way; each entry states the language of the document.", "", "- [Collections](collections.qmd)", "- [Documents](documents.qmd)", "- [French-English glossary](glossary.qmd)"]))
    o = []
    for r in RAY.values():
        o += [f"## {r['en']}", ""]
        for c in r["collections"]:
            o += [f"### {COL[c]['en']}", ""] + [f'- <a href="../volumes/{k.lower()}.html" hreflang="fr">{h(v["titre_en"])}</a> (in French, {lib("statuts", v["statut"], l).lower()})' for k, v in V.items() if v["collection"] == c] + [""]
    page(l, "collections", "Collections", "Seventeen collections in six groups.", "\n".join(o))
    page(l, "documents", "Documents", "Books, slides, exercises and animations, with filters.", documents(l))
    page(l, "glossary", "Glossary", "Terms in English and French.", "\n".join(["| English | French |", "|:--|:--|"] + [f"| {g['en']} | [{g['fr']}]{{lang=fr}} |" for g in sorted(GLO, key=lambda g: g["en"].lower())]))
    page(l, "about", "About", "What OPTIM is and who writes it.", f"{S['description'][l]}\n\n{S['auteur']}, {S['affiliation'][l]}.\n\n[Source code]({S['depot']})")
PIED = {"fr": f'<div class="pied"><div><p><strong>OPTIM</strong></p><p>{S["auteur"]}, {S["affiliation"]["fr"]}</p><p>Textes : <a class="ligne" href="https://creativecommons.org/licenses/by-nc-sa/4.0/deed.fr">CC BY-NC-SA 4.0</a>. Programmes : MIT.</p></div><div><a href="/projet/index.html">Le projet</a><a href="/projet/avancement.html">Avancement</a><a href="{S["depot"]}">Sources du site</a></div><div><a href="https://kebhic.github.io/mathematics/">Mathématiques</a><a href="https://kebhic.github.io/micro/">Microéconomie</a><a href="https://kebhic.github.io/macro/">Macroéconomie</a><a href="https://kebhic.github.io/stat_proba/">Statistique et probabilités</a><a href="https://kebhic.github.io/econometrics/">Econometrics</a></div></div>',
        "en": f'<div class="pied"><div><p><strong>OPTIM</strong></p><p>{S["auteur"]}, {S["affiliation"]["en"]}</p><p>Text: <a class="ligne" href="https://creativecommons.org/licenses/by-nc-sa/4.0/">CC BY-NC-SA 4.0</a>. Code: MIT.</p></div><div><a href="/about.html">About</a><a href="{S["depot"]}">Source code</a></div></div>'}
def projet(l):
    d = F["langues"][l]["dossier"]
    y = {"project": {"type": "website", "output-dir": "_sortie", "resources": ["_commun/*.js", "_commun/polices/*.woff2", "telechargements/*"]},
         "website": {"title": "OPTIM", "description": S["description"][l], "site-url": S["adresse"] + d, "search": {"location": "navbar", "type": "overlay"}, "page-footer": {"center": PIED[l]}, "navbar": {"left": [{"text": a, "href": b + ".qmd"} for a, b in S["menu"][l]]}},
         "lang": l, "format": {"html": {"theme": {"light": ["cosmo", "_commun/clair.scss"], "dark": ["cosmo", "_commun/sombre.scss"]}, "respect-user-color-scheme": True, "css": ["_commun/jetons.css", "_commun/site.css"], "highlight-style": {"light": "a11y", "dark": "a11y"}, "code-copy": True, "toc": False, "html-math-method": "mathml", "canonical-url": True}}, "execute": {"enabled": False}, "filters": ["_commun/filtres/optim.lua"]}
    (T / l / "_quarto.yml").write_text(json.dumps(y, ensure_ascii=False, indent=1), encoding="utf8")
    c = T / l / "_commun"; shutil.copytree(RACINE / "commun", c)
    if l == "fr": shutil.copytree(RACINE / "telechargements", T / l / "telechargements"); shutil.copy(RACINE / "bibliographie/references.bib", c)
    (c / "jetons.css").write_text(jetons(), encoding="utf8")
    for m in ("clair", "sombre"): (c / f"{m}.scss").write_text(scss(m), encoding="utf8")
def main():
    e = verifier() + contrastes()
    if e: print("Construction arrêtée.\n" + "\n".join(e)); return 1
    for d in (T, SITE): shutil.rmtree(d, ignore_errors=True)
    francais(); lecture(); fiches(); anglais()
    for l, d in F["langues"].items():
        if not d["interface"]: continue
        projet(l)
        r = subprocess.run([shutil.which("quarto") or "quarto", "render", str(T / l)], capture_output=True, text=True, encoding="utf8", errors="replace")
        if r.returncode: print(r.stderr[-3000:]); return 1
        shutil.copytree(T / l / "_sortie", SITE / d["dossier"], dirs_exist_ok=True)
    (SITE / "robots.txt").write_text("User-agent: *\nAllow: /\n" + "".join(f"Sitemap: {S['adresse']}{d['dossier'] + '/' if d['dossier'] else ''}sitemap.xml\n" for d in F["langues"].values() if d["interface"]), encoding="utf8")
    (SITE / ".nojekyll").touch()
    print({l: sum(a == l for a, _ in pages) for l in ("fr", "en")}, "pages dans", SITE); return 0
if __name__ == "__main__": sys.exit(main())
