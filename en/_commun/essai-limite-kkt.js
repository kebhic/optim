/* Essai de l'optimisation non linéaire, chapitre 7 : le séchoir avec 3x + 2y au plus égal à la limite, et le prix de cette limite. */
{
  const $ = i => document.getElementById(i), X = x => 34 + 60 * x, Y = y => 214 - 36 * y, nb = (v, d) => v.toLocaleString("fr", { minimumFractionDigits: d, maximumFractionDigits: d });
  const f = (x, y) => x + 2 * y + 32 / (x * y), choix = m => { const a = 1 + 3 * m, b = 2 + 2 * m; return [Math.cbrt(32 * b / a ** 2), Math.cbrt(32 * a / b ** 2)]; }, P = ([x, y]) => 3 * x + 2 * y;
  const resoudre = L => { if (P(choix(0)) <= L + 1e-9) return [choix(0), 0]; let i = 0, j = 1000; for (let k = 0; k < 90; k++) { const m = (i + j) / 2; if (P(choix(m)) > L) i = m; else j = m; } return [choix(j), j]; };
  const niveau = v => {
    const h = [], b = [];
    for (let x = 0.2; x < 9; x += 0.01) { const s = v - x, d = s * s - 256 / x; if (s > 0 && d >= 0) { h.push([x, (s + Math.sqrt(d)) / 4]); b.unshift([x, (s - Math.sqrt(d)) / 4]); } }
    return [...h, ...b].map(([x, y]) => `${X(x).toFixed(1)},${Y(y).toFixed(1)}`).join(" ");
  };
  const FOND = [12.2, 13, 16, 19].map(v => `<polygon points="${niveau(v)}" fill="none" stroke="var(--domaine)" stroke-width="1.2" opacity=".7"/>`).join(""), AXES = [0, 1, 2, 3, 4, 5].map(v => `<text x="${X(v)}" y="232" text-anchor="middle">${v}</text>`).join("") + [1, 2, 3, 4, 5].map(v => `<text x="26" y="${Y(v) + 4}" text-anchor="end">${v}</text>`).join("");
  $("es-l").innerHTML = `<label style="display:block;margin:.6rem 0">Puissance permise : <strong></strong><input type="range" min="6" max="18" step="0.5" value="10" style="display:block;width:100%;max-width:26rem;accent-color:var(--domaine)"></label>`;
  const R = $("es-l").querySelector("input"), S = $("es-l").querySelector("strong");
  const dessiner = () => {
    const L = +R.value, [p, m] = resoudre(L), c = f(...p), plus = f(...resoudre(L + 1)[0]);
    S.textContent = nb(L, 1);
    $("es-t").innerHTML = `<svg viewBox="0 0 390 240" role="img" aria-label="Carte des coûts, zone interdite et meilleur réglage permis" style="width:100%;max-width:32rem;height:auto;overflow:hidden;font:12px 'IBM Plex Sans',Arial,sans-serif;fill:var(--texte)"><defs><clipPath id="es-c"><rect x="34" y="4" width="352" height="210"/></clipPath></defs><g clip-path="url(#es-c)"><polygon points="${X(0)},${Y(L / 2)} ${X(L / 3)},${Y(0)} ${X(12)},${Y(0)} ${X(12)},${Y(12)} ${X(0)},${Y(12)}" fill="var(--texte2)" fill-opacity=".2"/>${FOND}${c > 12.02 ? `<polygon points="${niveau(c)}" fill="none" stroke="var(--domaine)" stroke-width="2.6"/>` : ""}<path d="M${X(0)} ${Y(L / 2)}L${X(L / 3)} ${Y(0)}" stroke="var(--erreur)" stroke-width="2.4"/><circle cx="${X(4)}" cy="${Y(2)}" r="6.5" fill="var(--optimum)" stroke="var(--suropt)"/><circle cx="${X(p[0]).toFixed(1)}" cy="${Y(p[1]).toFixed(1)}" r="4.5" fill="var(--texte)"/></g><path d="M34 6V214H386" fill="none" stroke="var(--texte)" stroke-width="1.5"/>${AXES}</svg>`;
    $("es-lu").innerHTML = `Meilleur réglage permis\u00a0: (${nb(p[0], 2)}\u00a0; ${nb(p[1], 2)}). Coût\u00a0: ${nb(c, 2)}. <strong>Prix de la limite\u00a0: ${nb(m, 2)}.</strong> ` + (m ? `Une unité de puissance de plus fait gagner ${nb(c - plus, 2)}.` : "La limite ne gêne plus\u00a0: une unité de plus ne vaut rien.");
  };
  R.addEventListener("input", dessiner);
  $("es-b").innerHTML = [8, 10, 12, 16].map(v => `<button class="bt" type="button" data-b="${v}">Limite ${v}</button>`).join("");
  $("es-b").addEventListener("click", ev => { const b = ev.target.closest("button"); if (b) { R.value = b.dataset.b; dessiner(); } });
  dessiner();
}
