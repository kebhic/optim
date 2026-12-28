/* Essai de l'optimisation non linéaire, chapitre 10 : le portefeuille au plus petit risque pour un rendement choisi. */
{
  const $ = i => document.getElementById(i), nb = (v, d) => v.toLocaleString("fr", { minimumFractionDigits: d, maximumFractionDigits: d }).replace("-", "−");
  const RENDEMENTS = [4, 8, 12], VARIANCES = [1, 4, 9], NOMS = ["A, prudent", "B, moyen", "C, risqué"];
  const parts = R => {
    let garde = [0, 1, 2];
    for (;;) {
      let a = 0, b = 0, c = 0;
      for (const i of garde) { a += 1 / VARIANCES[i]; b += RENDEMENTS[i] / VARIANCES[i]; c += RENDEMENTS[i] ** 2 / VARIANCES[i]; }
      if (garde.length == 1) return [0, 1, 2].map(i => +(i == garde[0]));
      const D = a * c - b * b, l = (c - b * R) / D, n = (a * R - b) / D, w = [0, 1, 2].map(i => garde.includes(i) ? (l + n * RENDEMENTS[i]) / VARIANCES[i] : 0), k = w.indexOf(Math.min(...w));
      if (w[k] > -1e-9) return w.map(v => Math.max(0, v));
      garde = garde.filter(i => i != k);
    }
  };
  const risque = w => Math.sqrt(w.reduce((s, v, i) => s + VARIANCES[i] * v * v, 0)), X = s => 44 + 108 * s, Y = r => 196 - 21 * (r - 4);
  const LIGNE = Array.from({ length: 81 }, (_, k) => { const r = 4 + k / 10; return `${X(risque(parts(r))).toFixed(1)},${Y(r).toFixed(1)}`; }).join(" ");
  const CADRE = [0, 1, 2, 3].map(v => `<text x="${X(v)}" y="222" text-anchor="middle">${v}</text>`).join("") + [4, 6, 8, 10, 12].map(v => `<text x="38" y="${Y(v) + 4}" text-anchor="end">${v}</text>`).join("");
  $("es-l").innerHTML = `<label style="display:block;margin:.6rem 0">Rendement demandé : <strong></strong><input type="range" min="4" max="12" step="0.1" value="8" style="display:block;width:100%;max-width:26rem;accent-color:var(--domaine)"></label>`;
  const R = $("es-l").querySelector("input"), S = $("es-l").querySelector("strong");
  const dessiner = () => {
    const r = +R.value, w = parts(r), s = risque(w), bas = r < 5.35;
    S.textContent = nb(r, 1) + "\u00a0%"; R.setAttribute("aria-valuetext", S.textContent);
    $("es-t").innerHTML = `<div style="display:grid;gap:.45rem;max-width:32rem;margin:.4rem 0 .8rem">${w.map((v, i) => `<div style="display:grid;grid-template-columns:5.6rem 1fr 3.2rem;gap:.5rem;align-items:center"><span>${NOMS[i]}</span><span style="height:1.1rem;border-bottom:1px solid var(--texte2)"><span style="display:block;height:100%;width:${(100 * v).toFixed(1)}%;background:var(--domaine)"></span></span><strong style="text-align:right">${nb(100 * v, 0)}\u00a0%</strong></div>`).join("")}</div><svg viewBox="0 0 390 244" role="img" aria-label="Rendement et risque : la frontière, et le portefeuille choisi" style="width:100%;max-width:32rem;height:auto;font:12px 'IBM Plex Sans',Arial,sans-serif;fill:var(--texte)"><path d="M44 14V206H384" fill="none" stroke="var(--texte)" stroke-width="1.5"/>${CADRE}<text x="214" y="240" text-anchor="middle">risque</text><text x="50" y="14">rendement (%)</text><polyline points="${LIGNE}" fill="none" stroke="var(--domaine)" stroke-width="3"/>${RENDEMENTS.map((v, i) => `<circle cx="${X(Math.sqrt(VARIANCES[i]))}" cy="${Y(v)}" r="4.5" fill="var(--texte)"/><text x="${X(Math.sqrt(VARIANCES[i])) + (i == 2 ? -9 : 9)}" y="${Y(v) + (i == 2 ? -6 : 4)}" text-anchor="${i == 2 ? "end" : "start"}">${"ABC"[i]} seul</text>`).join("")}<circle cx="${X(s).toFixed(1)}" cy="${Y(r).toFixed(1)}" r="7" fill="var(--optimum)" stroke="var(--suropt)" stroke-width="1.5"/></svg>`;
    $("es-lu").innerHTML = `Risque\u00a0: ${nb(s, 3)}. <strong>${bas ? "On peut avoir plus de rendement avec moins de risque\u00a0: montez vers 5,4\u00a0%." : w[0] < 5e-4 ? (w[1] < 5e-4 ? "Il ne reste que le placement C." : "Le placement A a disparu.") : "Les trois placements sont utiles."}</strong>`;
    $("es-b").querySelectorAll("button").forEach(b => b.setAttribute("aria-pressed", Math.abs(b.dataset.b - r) < .01));
  };
  $("es-b").innerHTML = [["5.4", "Le moins risqué"], ["8", "8\u00a0%"], ["11", "11\u00a0%"]].map(([v, n]) => `<button class="bt" type="button" data-b="${v}">${n}</button>`).join("");
  $("es-l").addEventListener("input", dessiner);
  $("es-b").addEventListener("click", ev => { const b = ev.target.closest("button"); if (b) { R.value = b.dataset.b; dessiner(); } });
  dessiner();
}
