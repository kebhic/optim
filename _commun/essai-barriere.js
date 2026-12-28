/* Essai de l'optimisation non linéaire, chapitre 9 : le chemin central du séchoir, avec une ou deux limites. */
{
  const $ = i => document.getElementById(i), X = x => 34 + 84 * (x - 0.4), Y = y => 214 - 68 * (y - 0.6), nb = (v, d) => v.toLocaleString("fr", { minimumFractionDigits: d, maximumFractionDigits: d }).replace("-", "−");
  const f = (x, y) => x + 2 * y + 32 / (x * y), MURS = [[3, 2, 10], [1, 0, 1.6]], MEILLEUR = [0, 14, 1.6 + 5.2 + 32 / 4.16], reste = (l, x, y) => l[2] - l[0] * x - l[1] * y;
  const B = (x, y, t, L) => { let v = f(x, y); if (Math.min(x, y) <= 0) return Infinity; for (const l of L) { const s = reste(l, x, y); if (s <= 0) return Infinity; v -= t * Math.log(s); } return v; };
  const centre = (t, L, p) => {
    let [x, y] = p;
    for (let k = 0; k < 200; k++) {
      let u = 1 - 32 / (x * x * y), v = 2 - 32 / (x * y * y), a = 64 / (x ** 3 * y), b = 32 / (x * y) ** 2, c = 64 / (x * y ** 3);
      for (const l of L) { const s = reste(l, x, y), m = t / s, q = m / s; u += m * l[0]; v += m * l[1]; a += q * l[0] ** 2; b += q * l[0] * l[1]; c += q * l[1] ** 2; }
      const D = a * c - b * b, d = (b * v - c * u) / D, e = (b * u - a * v) / D, g = u * d + v * e; let h = 1;
      if (-g < 1e-13) break;
      while (h > 1e-9 && B(x + h * d, y + h * e, t, L) > B(x, y, t, L) + 1e-4 * h * g + 1e-14) h /= 2;
      x += h * d; y += h * e;
    }
    return [x, y];
  };
  const niveau = v => {
    const h = [], b = [];
    for (let x = 0.3; x < 12; x += 0.01) { const s = v - x, d = s * s - 256 / x; if (s > 0 && d >= 0) { h.push([x, (s + Math.sqrt(d)) / 4]); b.unshift([x, (s - Math.sqrt(d)) / 4]); } }
    return [...h, ...b].map(([x, y]) => `${X(x).toFixed(1)},${Y(y).toFixed(1)}`).join(" ");
  };
  const FOND = [12.2, 13, 14, 16, 19].map(v => `<polygon points="${niveau(v)}" fill="none" stroke="var(--domaine)" stroke-width="1.2" opacity=".75"/>`).join(""), AXES = [1, 2, 3, 4].map(v => `<text x="${X(v)}" y="232" text-anchor="middle">${v}</text>`).join("") + [1, 2, 3].map(v => `<text x="26" y="${Y(v) + 4}" text-anchor="end">${v}</text>`).join("");
  let n = 1;
  $("es-l").innerHTML = `<label style="display:block;margin:.6rem 0">Nombre t : <strong></strong><input type="range" min="-1.5" max="3" step="0.25" value="-1" style="display:block;width:100%;max-width:26rem;accent-color:var(--domaine)"></label><p style="margin:0">Vers la droite, t diminue.</p>`;
  const R = $("es-l").querySelector("input"), S = $("es-l").querySelector("strong");
  const dessiner = () => {
    const L = MURS.slice(0, n), t = 10 ** -R.value, C = []; let p = [1, 1];
    for (let k = -1.5; k <= +R.value + 1e-9; k += 0.125) { p = centre(10 ** -k, L, p); C.push(p); }
    const [x, y] = p, c = f(x, y), P = L.map(l => t / reste(l, x, y)), ch = t >= 1 ? 1 : Math.min(4, Math.ceil(-Math.log10(t)) + 1);
    S.textContent = nb(t, ch); R.setAttribute("aria-valuetext", nb(t, ch));
    $("es-t").innerHTML = `<svg viewBox="0 0 390 240" role="img" aria-label="Carte des coûts et chemin central" style="width:100%;max-width:32rem;height:auto;overflow:hidden;font:12px 'IBM Plex Sans',Arial,sans-serif;fill:var(--texte)"><defs><clipPath id="es-c"><rect x="34" y="4" width="352" height="210"/></clipPath></defs><g clip-path="url(#es-c)"><polygon points="${X(0)},${Y(5)} ${n == 2 ? `${X(1.6)},${Y(2.6)} ${X(1.6)},${Y(0)}` : `${X(10 / 3)},${Y(0)}`} ${X(9)},${Y(0)} ${X(9)},${Y(9)} ${X(0)},${Y(9)}" fill="var(--texte2)" fill-opacity=".2"/>${FOND}<path d="M${X(0)} ${Y(5)}L${X(10 / 3)} ${Y(0)}${n == 2 ? `M${X(1.6)} ${Y(0)}V0` : ""}" stroke="var(--erreur)" stroke-width="2.4"/><circle cx="${X(4)}" cy="${Y(2)}" r="6.5" fill="var(--optimum)" stroke="var(--suropt)"/><polyline points="${C.map(q => `${X(q[0]).toFixed(1)},${Y(q[1]).toFixed(1)}`).join(" ")}" fill="none" stroke="var(--texte)" stroke-width="2.6"/><circle cx="${X(x).toFixed(1)}" cy="${Y(y).toFixed(1)}" r="5" fill="var(--texte)"/></g><path d="M34 6V214H386" fill="none" stroke="var(--texte)" stroke-width="1.5"/>${AXES}</svg>`;
    $("es-lu").innerHTML = `Réglage\u00a0: (${nb(x, 3)}\u00a0; ${nb(y, 3)}). Coût\u00a0: ${nb(c, 3)}. ${n == 2 ? "Prix estimés" : "Prix estimé"}\u00a0: ${P.map(v => nb(v, 2)).join(" et ")}. <strong>Écart réel\u00a0: ${nb(c - MEILLEUR[n], 3)}. Écart garanti\u00a0: ${nb(n * t, 3)}.</strong>`;
    $("es-b").querySelectorAll("button").forEach(b => b.setAttribute("aria-pressed", b.dataset.b == n));
  };
  $("es-b").innerHTML = `<button class="bt" type="button" data-b="1">Une limite</button><button class="bt" type="button" data-b="2">Deux limites</button>`;
  $("es-l").addEventListener("input", dessiner);
  $("es-b").addEventListener("click", ev => { const b = ev.target.closest("button"); if (b) { n = +b.dataset.b; dessiner(); } });
  dessiner();
}
