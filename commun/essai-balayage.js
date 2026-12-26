/* Essai de la programmation linéaire, chapitre 8 : balayer une ressource, un gain ou la taxe sur l'eau. */
{
  const $ = i => document.getElementById(i), svg = $("es-svg"), n = v => (Math.round(v * 100) / 100 || 0).toLocaleString("fr").replace("-", "−"), K = $("es-k"), C = $("es-c");
  const resoudre = (c, b) => {
    const T = [[1, 2, 1, 1, 0, 0, b[0]], [1, 3, 2, 0, 1, 0, b[1]], [1, 3, 1, 0, 0, 1, b[2]], [...c, 0, 0, 0, 0]], base = [3, 4, 5];
    for (let t = 0; t < 40; t++) {
      const k = T[3].findIndex((r, j) => j < 6 && r > 1e-9); if (k < 0) break; let s = -1, m = Infinity;
      for (let i = 0; i < 3; i++) if (T[i][k] > 1e-9) { const q = T[i][6] / T[i][k]; if (q < m - 1e-9 || (q < m + 1e-9 && base[i] < base[s])) { m = q; s = i; } }
      const p = T[s][k]; T[s] = T[s].map(v => v / p); T.forEach((l, i) => { if (i != s) { const f = l[k]; T[i] = l.map((v, j) => v - f * T[s][j]); } }); base[s] = k;
    }
    return [0, 1, 2].map(j => { const i = base.indexOf(j); return i < 0 ? 0 : T[i][6]; });
  };
  const S = { t: { nom: "Tomates", fin: 100, pas: 1, v: 40, R: [0, 35, 70, 100], f: q => [[4, 9, 6], [q, 70, 80]], y: "gain", p: (a, b) => `Une tonne vaut ${n((b[1] - a[1]) / (b[0] - a[0]))}.` },
    s: { nom: "Gain d’un lot de sauce", fin: 12, pas: 0.1, v: 6, R: [0, 4.5, 5, 8, 12], f: q => [[4, 9, q], [40, 70, 80]], y: "gain", p: (a, b) => `La pente est ${n((b[1] - a[1]) / (b[0] - a[0]))} : le nombre de lots de sauce.` },
    e: { nom: "Taxe sur l’eau", fin: 6, pas: 0.1, v: 0.5, R: [0, 1, 1.5, 4.5, 6], f: q => [[4 - q, 9 - 2 * q, 6 - 2 * q], [40, 70, 80]], y: "gain moins la taxe", p: (a, b) => `L’usine utilise ${n(-(b[1] - a[1]) / (b[0] - a[0]))} unités d’eau.` } };
  let q = S.t;
  const val = v => { const [c, b] = q.f(v), x = resoudre(c, b); return [x, c.reduce((t, k, j) => t + k * x[j], 0)]; };
  const dessiner = () => {
    const v = +C.value, [x, g] = val(v), P = q.R.map(r => [r, val(r)[1]]), W = svg.clientWidth, H = 250, m = Math.max(...P.map(p => p[1])) || 1, X = r => 44 + (W - 60) * r / q.fin, Y = w => 210 - 172 * w / m, i = Math.max(1, P.findIndex(p => v <= p[0] + 1e-9)), coin = q.R.slice(1, -1).some(r => Math.abs(r - v) < 1e-6);
    $("es-n").textContent = q.nom; $("es-o").textContent = n(v); svg.setAttribute("height", H); svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    svg.innerHTML = `<path d="M44 20V210H${W - 8}" fill="none" stroke="var(--texte2)"/><text x="50" y="26">${q.y}</text>` + q.R.slice(1, -1).map(r => `<path d="M${X(r)} ${Y(val(r)[1])}V210" stroke="var(--texte2)" stroke-dasharray="4 4"/>`).join("") + q.R.slice(1, -1).map((r, k, R) => `<text x="${X(r)}" y="230" text-anchor="${k && X(r) - X(R[k - 1]) < 30 ? "start" : R[k + 1] && X(R[k + 1]) - X(r) < 30 ? "end" : "middle"}">${n(r)}</text>`).join("") + `<polyline points="${P.map(p => X(p[0]).toFixed(1) + "," + Y(p[1]).toFixed(1)).join(" ")}" fill="none" stroke="var(--domaine)" stroke-width="4"/><circle cx="${X(v)}" cy="${Y(g)}" r="8" fill="var(--texte)"/>`;
    $("es-lu").textContent = `Plan : ${n(x[0])} de jus, ${n(x[1])} de concentré, ${n(x[2])} de sauce. ` + (q == S.e ? "Gain moins la taxe" : "Gain") + ` : ${n(g)}. ` + (coin ? "C’est un point de rupture : le plan change de direction ici." : q.p(P[i - 1], P[i]));
  };
  K.addEventListener("change", () => { q = S[K.value]; C.max = q.fin; C.step = q.pas; C.value = q.v; dessiner(); }); C.addEventListener("input", dessiner); new ResizeObserver(dessiner).observe(svg.parentNode);
}
