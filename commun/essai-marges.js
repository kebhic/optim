/* Essai de la programmation linéaire, chapitre 7 : changer deux gains et deux ressources, voir ce qui tient. */
{
  const $ = i => document.getElementById(i), svg = $("es-svg"), n = v => (Math.round(v * 100) / 100 || 0).toLocaleString("fr").replace("-", "−");
  const resoudre = (c, b) => {
    const T = [[1, 2, 1, 1, 0, 0, b[0]], [1, 3, 2, 0, 1, 0, b[1]], [1, 3, 1, 0, 0, 1, b[2]], [...c, 0, 0, 0, 0]], base = [3, 4, 5];
    for (let t = 0; t < 40; t++) {
      const k = T[3].findIndex((r, j) => j < 6 && r > 1e-9); if (k < 0) break; let s = -1, m = Infinity;
      for (let i = 0; i < 3; i++) if (T[i][k] > 1e-9) { const q = T[i][6] / T[i][k]; if (q < m - 1e-9 || (q < m + 1e-9 && base[i] < base[s])) { m = q; s = i; } }
      const p = T[s][k]; T[s] = T[s].map(v => v / p); T.forEach((l, i) => { if (i != s) { const f = l[k]; T[i] = l.map((v, j) => v - f * T[s][j]); } }); base[s] = k;
    }
    return [0, 1, 2].map(j => { const i = base.indexOf(j); return i < 0 ? 0 : T[i][6]; });
  };
  const part = (d, bas, haut) => 100 * (d < 0 ? -d / bas : d / haut);
  const dessiner = () => {
    const [j, s, t, h] = [1, 2, 3, 4].map(i => +$("es-" + i).value); [j, s, t, h].forEach((v, i) => $(`es-${i + 1}o`).textContent = n(v));
    const x = resoudre([j, 9, s], [t, h, 80]), g = j * x[0] + 9 * x[1] + s * x[2], P = [["Gains", part(j - 4, 1, 2) + part(s - 6, 1, 2)], ["Ressources", part(t - 40, 5, 30) + part(h - 70, 30, 10)]];
    const plan = 9 - j - s <= 1e-9 && s - 2 * j <= 1e-9 && j - s <= 1e-9, prix = 2 * t - h >= -1e-9 && h - t >= -1e-9 && 80 - t >= -1e-9;
    const W = svg.clientWidth, H = 168, f = (W - 16) / 200; svg.setAttribute("height", H); svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    svg.innerHTML = P.map(([nom, p], i) => { const y = 30 + 74 * i, ok = p <= 100 + 1e-6; return `<text x="8" y="${y - 9}">${nom} : ${n(Math.round(p))} % des marges</text><rect x="8" y="${y}" width="${200 * f}" height="28" fill="none" stroke="var(--texte2)"/><rect x="8" y="${y}" width="${(Math.min(p, 200) * f).toFixed(1)}" height="28" fill="var(${ok ? "--domaine" : "--erreur"})" fill-opacity=".6"/><path d="M${8 + 100 * f} ${y - 5}v38" stroke="var(--texte)" stroke-width="3"/>`; }).join("");
    const m = plan && prix ? "La base est encore la bonne." : "La base a changé" + (!plan && !prix ? ", à cause des gains et des ressources." : plan ? ", à cause des ressources." : ", à cause des gains.");
    $("es-lu").textContent = `Meilleur plan : ${n(x[0])} de jus, ${n(x[1])} de concentré, ${n(x[2])} de sauce. Gain : ${n(g)}. ` + m + (plan && prix && P.some(q => q[1] > 100 + 1e-6) ? " La règle des 100 % ne le garantissait pas : elle est prudente." : "");
  };
  [1, 2, 3, 4].forEach(i => $("es-" + i).addEventListener("input", dessiner)); new ResizeObserver(dessiner).observe(svg.parentNode);
}
