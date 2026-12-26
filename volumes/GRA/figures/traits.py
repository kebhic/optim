"""Outils de dessin communs aux figures du volume. Écrit les SVG du site et les PDF (clair, sombre, exposé)."""
import re, shutil, subprocess, sys
from pathlib import Path
ICI = Path(__file__).resolve().parent; sys.path.insert(0, str(ICI.parents[2] / "outils"))
from design import K as COUL
def t(x, y, s, a="start", c="texte", b=0, k=15): return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}" style="font:{600 if b else 400} {k}px &quot;IBM Plex Sans&quot;,Arial,sans-serif;fill:var(--{c})">{s}</text>'
def l(p, c="texte", w=1.5, d="", f="none"): return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="{f}" stroke="var(--{c})" stroke-width="{w}"' + (f' stroke-dasharray="{d}"' if d else "") + ' stroke-linejoin="round"/>'
def poly(p, c, o=1): return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="var(--{c})" fill-opacity="{o}"/>'
def opt(x, y, s, dx=0, dy=-44):
    w = 8.3 * len(s) + 20
    return f'<rect x="{x + dx - w / 2:.1f}" y="{y + dy:.1f}" width="{w:.1f}" height="28" fill="var(--optimum)"/>' + t(x + dx, y + dy + 19, s, "middle", "suropt", 1) + f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7.5" fill="var(--optimum)" stroke="var(--suropt)" stroke-width="2"/>'
def ecrire(nom, h, alt, *e):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" class="fig" viewBox="0 0 760 {h}" role="img" aria-label="{alt}">' + "".join(e) + "</svg>"
    (ICI / f"{nom}.svg").write_text(s, encoding="utf8"); (ICI / "pdf").mkdir(exist_ok=True)
    if not shutil.which("rsvg-convert"): return print(nom, ": SVG seul, rsvg-convert absent ; les PDF fournis restent valables")
    for m in ("clair", "sombre"):
        u = re.sub(r"var\(--(\w+)\)", lambda x: COUL[x[1]][m], s)
        subprocess.run(["rsvg-convert", "-f", "pdf", "-o", str(ICI / "pdf" / f"{nom}-{m}.pdf")], input=u.encode(), check=True)
        g = re.sub(r"(\d+)px &quot;", lambda x: f"{round(int(x[1]) * 1.3)}px &quot;", u).replace('viewBox="0 0 760', 'viewBox="-24 -6 812')  # lettres plus grandes pour la projection
        g = re.sub(r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="28"', lambda x: f'<rect x="{float(x[1]) - float(x[3]) * .15:.1f}" y="{float(x[2]) - 4}" width="{float(x[3]) * 1.3:.1f}" height="34"', g)
        subprocess.run(["rsvg-convert", "-f", "pdf", "-o", str(ICI / "pdf" / f"{nom}-{m}-expose.pdf")], input=g.encode(), check=True)
nb = lambda v: f"{v:,.0f}".replace(",", "\u00a0")
