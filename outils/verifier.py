"""Contrôle le registre. Une seule erreur bloque la construction.   python outils/verifier.py"""
import collections, re, sys
from registre import *
err = []
def dit(*m): err.append(" ".join(map(str, m)))
def verifier():
    err.clear()
    # collections et rayons
    if sorted(c for r in RAY.values() for c in r["collections"]) != sorted(COL): dit("chaque collection doit être dans un rayon et un seul")
    if len({c["adresse"] for c in COL.values()}) != len(COL): dit("deux collections ont la même adresse")
    # volumes
    champs = {"titre", "titre_en", "collection", "niveau", "langue", "statut", "prerequis", "externes", "methodes", "applications", "usage", "chapitres"}
    rang = lambda v: F["niveaux"][V[v]["niveau"]]["rang"]
    def cycle(v, vus):
        for p in V[v]["prerequis"]:
            if p in vus: dit(v, "prérequis en boucle par", p); return
            if p in V: cycle(p, vus | {p})
    for k, v in V.items():
        if not re.fullmatch(r"[A-Z]{3}", k): dit(k, "le code doit avoir trois lettres")
        for c in champs - set(v): dit(k, "champ manquant :", c)
        if champs - set(v): continue
        if v["collection"] not in COL: dit(k, "collection inconnue")
        for f in ("niveau", "langue", "statut"):
            if v[f] not in F[f + ("x" if f == "niveau" else "s")]: dit(k, f, "inconnu :", v[f])
        for f in ("methodes", "applications"):
            if not v[f]: dit(k, f, "vide")
            for x in v[f]:
                if x not in F[f]: dit(k, f, "valeur inconnue :", x)
        for p in v["prerequis"]:
            if p not in V: dit(k, "prérequis inconnu :", p)
            elif rang(p) > rang(k): dit(k, "demande", p, "de niveau supérieur")
        for x in v["externes"]:
            if x not in E: dit(k, "volume extérieur inconnu :", x)
            elif E[x]["etat"] != "disponible": dit(k, "demande", x, "qui n'est pas publié")
        cycle(k, {k})
    # ressources
    oblig = {"type", "volume", "titre", "auteur", "langue", "statut", "description", "motscles"}
    for k, r in R.items():
        for c in oblig - set(r): dit(k, "champ manquant :", c)
        if oblig - set(r): continue
        if r["volume"] not in V: dit(k, "volume inconnu"); continue
        if r["type"] not in F["types"] or not k.endswith(r["type"]) or not k.startswith(r["volume"]): dit(k, "identifiant et type ou volume en désaccord")
        if r["langue"] not in F["langues"]: dit(k, "langue inconnue")
        if r["statut"] not in F["statuts"]: dit(k, "statut inconnu")
        n = r.get("chapitre")
        if n is not None and not 1 <= n <= len(V[r["volume"]]["chapitres"]): dit(k, "chapitre inexistant")
        t = r.get("traduction_de")
        if t and (t not in R or R[t]["langue"] == r["langue"]): dit(k, "original de la traduction introuvable, ou dans la même langue")
        if r["statut"] in ("disponible", "revision"):
            for c in ("version", "date", "fichiers", "controles"):
                if not r.get(c): dit(k, "disponible, mais sans", c)
            for f in r.get("fichiers", []):
                if not f.startswith("https://") and not (RACINE / f).is_file(): dit(k, "fichier absent :", f)
        elif r.get("fichiers"): dit(k, "a des fichiers, mais son statut est", r["statut"])
    for k, v in V.items():
        if v["statut"] == "disponible" and not any(r["volume"] == k and r["statut"] == "disponible" for r in R.values()): dit(k, "volume disponible sans document disponible")
    # sujets
    att = collections.defaultdict(set)
    for s in SUJ:
        att[s["nom"]].add((s["volume"], s["chapitre"]))
        if s["volume"] in V:
            if not 1 <= s["chapitre"] <= len(V[s["volume"]]["chapitres"]): dit("sujet", s["nom"], ": chapitre inexistant")
        elif s["volume"] not in E: dit("sujet", s["nom"], ": volume inconnu")
    for n, a in att.items():
        if len(a) > 1: dit("sujet", n, ": deux places")
    # parcours, glossaire, facettes, langues
    for k, p in P.items():
        for i, v in enumerate(p["volumes"]):
            for q in V[v]["prerequis"]:
                if q not in p["volumes"][:i]: dit("parcours", k, ":", v, "vient avant son prérequis", q)
    vus = collections.Counter(g["fr"] for g in GLO)
    for g in GLO:
        if g["volume"] not in V: dit("glossaire", g["fr"], ": volume inconnu")
        if vus[g["fr"]] > 1: dit("glossaire", g["fr"], ": en double")
    for f in ("methodes", "applications"):
        for x in F[f]:
            if not any(x in v[f] for v in V.values()): dit(f, x, ": filtre qui ne mène à rien")
    for l, d in F["langues"].items():
        if d["interface"] and (l not in S["titre"] or l not in S["menu"]): dit("langue", l, ": titre ou menu manquant")
    return list(err)
if __name__ == "__main__":
    e = verifier()
    print("\n".join(e) if e else f"Registre correct : {len(COL)} collections, {len(V)} volumes, {sum(len(v['chapitres']) for v in V.values())} chapitres, {len(R)} documents, {len({s['nom'] for s in SUJ})} sujets, {len(GLO)} termes.")
    sys.exit(bool(e))
