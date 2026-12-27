"""Couleurs, contrastes, pictogrammes et couvertures."""
from html import escape as h
from registre import *
D = lire("design"); K = D["couleurs"]
def _l(c):
    v = [int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    v = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in v]
    return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]
def rapport(a, b, m):
    x, y = sorted((_l(K[a][m]), _l(K[b][m])), reverse=True); return (x + .05) / (y + .05)
def contrastes():
    return [f"contraste {m} {a} sur {b} : {rapport(a, b, m):.2f}, il faut {s}" for a, b, s in D["controle"]["paires"] for m in ("clair", "sombre") if rapport(a, b, m) < s]
def jetons():
    f = lambda m: "".join(f"--{k}:{v[m]};" for k, v in K.items())
    return f":root,body.quarto-light{{color-scheme:light;{f('clair')}}}\nbody.quarto-dark{{color-scheme:dark;{f('sombre')}}}\n"
def scss(m):
    c = lambda k: K[k][m]
    return f'''/*-- scss:defaults --*/
$web-font-path: false;
$body-bg: {c("fond")}; $body-color: {c("texte")}; $primary: {c("domaine")}; $link-color: {c("domaine")}; $border-color: {c("filet")};
$font-family-sans-serif: "IBM Plex Sans", "Segoe UI", Arial, sans-serif; $font-family-monospace: "IBM Plex Mono", Consolas, monospace;
$headings-font-weight: 600; $headings-color: {c("texte")}; $font-size-root: 17px; $line-height-base: 1.55; $border-radius: 0; $enable-shadows: false;
$navbar-bg: {c("fond")}; $navbar-fg: {c("texte")}; $navbar-hl: {c("domaine")}; $code-bg: {c("surface")}; $code-color: {c("texte")};
$input-bg: {c("surface")}; $input-border-color: {c("bord")}; $table-bg: transparent;
'''
# Un pictogramme par rayon, tracé dans le même carré de 24.
PIC = {
 "MOD": '<path d="M4 3v17h17"/><path d="M7 16 18 5"/><path d="M7 7h3M7 10h1"/>',
 "OPT": '<path d="M4 20V9l7-4 8 7v8z"/><circle cx="11" cy="5" r="2" class="plein"/>',
 "DEC": '<path d="M3 12h6M9 12l9-7M9 12h10M9 12l9 7"/><path d="M7 10l2 2-2 2"/>',
 "GER": '<path d="M3 20h18"/><path d="M4 20V6l6 14V6l6 14V6l5 11"/>',
 "FIN": '<path d="M4 3v17h17"/><path d="M20 5C11 6 8 11 8 18"/><circle cx="11" cy="9.500" r="1.800" class="plein"/>',
 "CAL": '<path d="M5 6h6v5h7M5 18h6v-7"/><circle cx="4" cy="6" r="1.800"/><circle cx="4" cy="18" r="1.800"/><circle cx="19.800" cy="11" r="1.800" class="plein"/>'}
# Un dessin de couverture par collection.
MOTIF = {
 1: PIC["MOD"], 2: '<path d="M3 20h18"/><path d="M4 5c3 17 11 17 16 0"/><path d="M8 20 21 9"/>', 3: PIC["OPT"],
 4: '<ellipse cx="13" cy="11" rx="9" ry="7"/><ellipse cx="13" cy="11" rx="5.500" ry="4.200"/><path d="M4 21 7 13l5 2 1-4"/><circle cx="13" cy="11" r="1.300" class="plein"/>',
 5: '<path d="M5 20V10l7-5 8 6v9z"/><g class="plein" stroke="none"><circle cx="8" cy="17" r="1"/><circle cx="12" cy="17" r="1"/><circle cx="16" cy="17" r="1"/><circle cx="8" cy="13" r="1"/><circle cx="12" cy="13" r="1"/><circle cx="16" cy="13" r="1"/><circle cx="12" cy="9" r="1"/></g>',
 6: PIC["DEC"], 7: '<path d="M3 20h5v-5h5v-5h5V5h4"/><circle cx="8" cy="15" r="1.300" class="plein"/><circle cx="13" cy="10" r="1.300" class="plein"/><circle cx="18" cy="5" r="1.300" class="plein"/>',
 8: PIC["GER"], 9: '<path d="M3 19h18M4 19v-6h4v6M10 19V8h4v11M16 19v-9h4v9"/><path d="M3 5h18" stroke-dasharray="2 1.500"/>',
 10: '<circle cx="5" cy="13" r="2"/><circle cx="12" cy="7" r="2"/><circle cx="12" cy="19" r="2"/><circle cx="20" cy="13" r="2" class="plein"/><path d="M6.600 11.700 10.400 8.300M6.600 14.300l3.800 3.400M13.600 8.300l4.800 3.500M13.600 17.700l4.800-3.500"/>',
 11: '<circle cx="12" cy="13" r="2.200" class="plein"/><path d="M12 13 4 7M12 13l9-6M12 13l-7 7M12 13l8 7M12 13V4"/><g><circle cx="4" cy="7" r="1.300"/><circle cx="21" cy="7" r="1.300"/><circle cx="5" cy="20" r="1.300"/><circle cx="20" cy="20" r="1.300"/><circle cx="12" cy="4" r="1.300"/></g>',
 12: '<path d="M12 4l8 6-3 10H7L4 10z"/><path d="M12 8l5 3-2.500 6L8 18l-1-6z" /><path d="M12 13V4M12 13l8-3M12 13l5 7M12 13l-5 7M12 13l-8-3" stroke-width=".35"/>',
 13: '<path d="M3 9l3 8 3-5 3 8 4-13 3 7 2-3"/><circle cx="12" cy="18" r="1.400" class="plein"/>',
 14: '<path d="M4 5h16v16H4zM12 5v16M4 13h16"/><circle cx="16" cy="17" r="1.600" class="plein"/>', 15: PIC["FIN"],
 16: '<path d="M3 20h18"/><path d="M4 17c6 0 7-10 16-11"/><g class="plein" stroke="none"><circle cx="6" cy="15" r=".9"/><circle cx="9" cy="17" r=".9"/><circle cx="11" cy="11" r=".9"/><circle cx="14" cy="11" r=".9"/><circle cx="16" cy="6" r=".9"/><circle cx="19" cy="9" r=".9"/></g>',
 17: '<path d="M9 5l-6 7 6 7M15 5l6 7-6 7"/>'}
# Un dessin propre à un volume, quand il diffère de celui de sa collection.
MOTIF_V = {"NLN": '<g transform="rotate(-22 12 12)"><ellipse cx="12" cy="12" rx="10" ry="5.800"/><ellipse cx="12" cy="12" rx="6" ry="3.200"/></g><g class="plein" stroke="none"><circle cx="12" cy="12" r="1.300"/></g>', "ENT": '<path d="M3 4.500h4v4H3zM15 4.500h4v4h-4zM9 10h4v4H9zM3 15.500h4v4H3zM9 15.500h4v4H9z"/><g class="plein" stroke="none"><path d="M9 4.500h4v4H9zM3 10h4v4H3zM15 10h4v4h-4zM15 15.500h4v4h-4z"/></g>', "GRA": '<path d="M3 12 7 6h9l4 6-4 6H7zM7 6l4.500 6L16 6M7 18l4.500-6 4.500 6"/><g class="plein" stroke="none"><circle cx="3" cy="12" r="1.200"/><circle cx="7" cy="6" r="1.200"/><circle cx="7" cy="18" r="1.200"/><circle cx="11.500" cy="12" r="1.200"/><circle cx="16" cy="6" r="1.200"/><circle cx="16" cy="18" r="1.200"/><circle cx="20" cy="12" r="1.200"/></g>'}
def motif(k): return f'<svg class="motif" viewBox="0 0 24 24" aria-hidden="true">{MOTIF_V.get(k) or MOTIF[V[k]["collection"]]}</svg>'
def luc(n):
    import re
    s = (RACINE / "commun" / "icones" / f"{n}.svg").read_text(encoding="utf8")
    return '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">' + re.search(r"<svg[^>]*>(.*)</svg>", s, re.S)[1].strip() + "</svg>"
def pic(r, c="pic"): return f'<svg class="{c}" viewBox="0 0 24 24" aria-hidden="true">{PIC[r]}</svg>'
def rayon(k): return next(r for r, x in RAY.items() if V[k]["collection"] in x["collections"])
def couverture(k):
    v = V[k]; r = rayon(k)
    return f'<span class="couv r-{r}">{motif(k)}<span class="couv-t">{h(v["titre"])}</span><span class="couv-n">{h(F["niveaux"][v["niveau"]]["fr"])}</span></span>'
