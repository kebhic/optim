/* Essai de l'optimisation non linéaire, chapitre 5 : choisir le rayon de la région de confiance, puis avancer ou refuser. */
{
  const $ = i => document.getElementById(i), X = x => 34 + 34 * x, Y = y => 214 - 34 * y, nb = (v, d) => v.toLocaleString("fr", { minimumFractionDigits: d, maximumFractionDigits: d }).replace("-", "−"), DEPART = [8, 4];
  const f = (x, y) => Math.min(x, y) > 0 ? x + 2 * y + 32 / (x * y) : Infinity;
  const niveau = v => {
    const h = [], b = [];
    for (let x = 0.3; x < 14.5; x += 0.01) { const s = v - x, d = s * s - 256 / x; if (s > 0 && d >= 0) { h.push([x, (s + Math.sqrt(d)) / 4]); b.unshift([x, (s - Math.sqrt(d)) / 4]); } }
    return [...h, ...b].map(([x, y]) => `${X(x).toFixed(1)},${Y(y).toFixed(1)}`).join(" ");
  };
  const FOND = [12.2, 13, 14, 16].map(v => `<polygon points="${niveau(v)}" fill="none" stroke="var(--domaine)" stroke-width="1.6"/>`).join("") + [0, 2, 4, 6, 8, 10].map(v => `<text x="${X(v)}" y="232" text-anchor="middle">${v}</text>`).join("") + [1, 2, 3, 4, 5].map(v => `<text x="26" y="${Y(v) + 4}" text-anchor="end">${v}</text>`).join("");
  let P = [[...DEPART]], essais = 0, refus = 0, mot = "";
  const essai = R => {
    const [x, y] = P[P.length - 1], u = 1 - 32 / (x * x * y), v = 2 - 32 / (x * y * y), a = 64 / (x ** 3 * y), b = 32 / (x * y) ** 2, c = 64 / (x * y ** 3);
    const pas = m => { const D = (a + m) * (c + m) - b * b; return [(b * v - (c + m) * u) / D, (b * u - (a + m) * v) / D]; }, L = m => Math.hypot(...pas(m));
    let m = 0;
    if (L(0) > R) { let i = 0, j = Math.hypot(u, v) / R; for (let k = 0; k < 80; k++) { m = (i + j) / 2; if (L(m) > R) i = m; else j = m; } }
    const [d, e] = pas(m), prevue = -(u * d + v * e) - (a * d * d + 2 * b * d * e + c * e * e) / 2, reelle = f(x, y) - f(x + d, y + e);
    return { q: [x + d, y + e], m, prevue, reelle, rho: reelle / prevue };
  };
  $("es-l").innerHTML = `<label style="display:block;margin:.6rem 0">Rayon : <strong></strong><input type="range" min="0.5" max="6" step="0.5" value="1" style="display:block;width:100%;max-width:26rem;accent-color:var(--domaine)"></label>`;
  const R = $("es-l").querySelector("input"), S = $("es-l").querySelector("strong"), arrive = () => { const [x, y] = P[P.length - 1]; return Math.max(Math.abs(x - 4), Math.abs(y - 2)) < 0.01; };
  const dessiner = () => {
    const r = +R.value, [x, y] = P[P.length - 1], fin = arrive(), t = essai(r), bon = t.rho > 0.1, pt = (p, c, w) => `<circle cx="${X(p[0]).toFixed(1)}" cy="${Y(p[1]).toFixed(1)}" r="${w}" fill="var(--${c})"/>`;
    S.textContent = nb(r, 1);
    $("es-t").innerHTML = `<svg viewBox="0 0 390 240" role="img" aria-label="Carte des coûts, avec le cercle choisi et le déplacement proposé" style="width:100%;max-width:32rem;height:auto;overflow:hidden;font:12px 'IBM Plex Sans',Arial,sans-serif;fill:var(--texte)"><defs><clipPath id="es-c"><rect x="34" y="4" width="354" height="210"/></clipPath></defs><path d="M34 6V214H386" fill="none" stroke="var(--texte)" stroke-width="1.5"/>${FOND}<circle cx="${X(4)}" cy="${Y(2)}" r="6" fill="var(--optimum)" stroke="var(--suropt)"/><g clip-path="url(#es-c)">${fin ? "" : `<circle cx="${X(x)}" cy="${Y(y)}" r="${34 * r}" fill="none" stroke="var(--texte2)" stroke-width="1.8" stroke-dasharray="6 4"/><path d="M${X(x)} ${Y(y)}L${X(t.q[0])} ${Y(t.q[1])}" stroke="var(--${bon ? "texte" : "erreur"})" stroke-width="2" stroke-dasharray="4 3"/>` + pt(t.q, bon ? "texte" : "erreur", 4)}<polyline points="${P.map(p => `${X(p[0]).toFixed(1)},${Y(p[1]).toFixed(1)}`).join(" ")}" fill="none" stroke="var(--texte)" stroke-width="2.4"/>${P.map(p => pt(p, "texte", 3)).join("")}</g></svg>`;
    $("es-lu").innerHTML = (mot ? `<strong>${mot}</strong><br>` : "") + (fin ? `Vous êtes au minimum, après ${essais} essais, ${refus ? `dont ${refus} refusé${refus > 1 ? "s" : ""}` : "sans refus"}. Le coût est 12.` : `Baisse prévue\u00a0: ${nb(t.prevue, 3)}. Baisse réelle\u00a0: ${isFinite(t.reelle) ? nb(t.reelle, 3) : "aucune, car on sort du domaine"}. ${isFinite(t.rho) ? `Rapport\u00a0: ${nb(t.rho, 2)}. ` : ""}${t.m ? "Le cercle gêne\u00a0: on va au bord." : "Le cercle ne gêne pas\u00a0: c’est un pas de Newton."}`);
    $("es-b").querySelector("[data-b=a]").disabled = fin;
  };
  $("es-b").innerHTML = `<button class="bt" type="button" data-b="a">Essayer ce déplacement</button><button class="bt" type="button" data-b="r">Recommencer</button>`;
  $("es-l").addEventListener("input", () => { mot = ""; dessiner(); });
  $("es-b").addEventListener("click", ev => {
    const b = ev.target.closest("button"); if (!b) return;
    if (b.dataset.b == "r") { P = [[...DEPART]]; essais = refus = 0; mot = ""; R.value = 1; }
    else { const t = essai(+R.value); essais++; if (t.rho > 0.1) { P.push(t.q); mot = "On avance."; } else { refus++; mot = "On refuse\u00a0: réduisez le rayon."; } }
    dessiner();
  });
  dessiner();
}
