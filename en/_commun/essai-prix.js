/* Essai des graphes, chapitre 5 : changer la demande, et voir le flot le moins cher et le prix du dernier mètre cube. */
{
  const $ = i => document.getElementById(i), svg = $("es-svg"), C = { RA: 5, RB: 9, AC: 7, BC: 3, AD: 3, BE: 6, CD: 5, CE: 4, DH: 9, EH: 6 }, K = { RA: 9, RB: 6, AC: 1, BC: 3, AD: 8, BE: 3, CD: 5, CE: 7, DH: 2, EH: 9 }, P = { R: [0, 1], A: [1, 0], B: [1, 2], C: [2, 1], D: [3, 0], E: [3, 2], H: [4, 1] }, inv = e => e[1] + e[0], n = x => x.toLocaleString("fr", { maximumFractionDigits: 2 });
  const flot = v => {
    const r = {}, k = {}, T = []; for (const e in C) { r[e] = C[e]; r[inv(e)] = 0; k[e] = K[e]; k[inv(e)] = -K[e]; }
    for (let q = 0; q < v;) {
      const d = { R: [0, "R"] }; for (let i = 0; i < 6; i++) for (const e in r) if (r[e] > 0 && d[e[0]] && (!d[e[1]] || d[e[0]][0] + k[e] < d[e[1]][0])) d[e[1]] = [d[e[0]][0] + k[e], d[e[0]][1] + e[1]];
      const [p, t] = d.H, A = [...t].slice(1).map((b, i) => t[i] + b), m = Math.min(v - q, ...A.map(e => r[e])); for (const e of A) { r[e] -= m; r[inv(e)] += m; } q += m; T.push([t, p, m]);
    }
    return [r, T];
  };
  const dessiner = () => {
    const v = +$("es-v").value, [r, T] = flot(v), W = svg.clientWidth, H = 260, R = W > 500 ? 19 : 14, X = a => R + 4 + (W - 2 * R - 8) * P[a][0] / 4, Y = a => 34 + 95 * P[a][1], l = W > 500 ? 44 : 34, total = T.reduce((s, [, p, m]) => s + p * m, 0);
    $("es-vo").textContent = v; svg.setAttribute("height", H); svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    svg.innerHTML = Object.keys(C).map(e => {
      const f = C[e] - r[e], a = [X(e[0]), Y(e[0])], b = [X(e[1]), Y(e[1])], u = Math.hypot(b[0] - a[0], b[1] - a[1]), d = [(b[0] - a[0]) / u, (b[1] - a[1]) / u], q = [b[0] - d[0] * (R + 2), b[1] - d[1] * (R + 2)], z = [q[0] - d[0] * 11, q[1] - d[1] * 11], k = f == C[e] ? "erreur" : f ? "domaine" : "texte2", m = [a[0] + (b[0] - a[0]) * .46, a[1] + (b[1] - a[1]) * .46];
      return `<path d="M${a}L${z}" stroke="var(--${k})" stroke-width="${f ? 5 : 2}"${f ? "" : ' stroke-dasharray="6 5"'}/><polygon points="${q} ${z[0] - d[1] * 7},${z[1] + d[0] * 7} ${z[0] + d[1] * 7},${z[1] - d[0] * 7}" fill="var(--${k})"/><rect x="${m[0] - l / 2}" y="${m[1] - 11}" width="${l}" height="22" fill="var(--fond)"/><text x="${m[0]}" y="${m[1] + 5}" text-anchor="middle">${f}/${C[e]}</text>`;
    }).join("") + Object.keys(P).map(a => `<circle cx="${X(a)}" cy="${Y(a)}" r="${R}" fill="var(--domaine)"/><text x="${X(a)}" y="${Y(a) + 5}" text-anchor="middle" style="fill:var(--fond);font-weight:600">${a}</text>`).join("");
    $("es-lu").textContent = `Trajets : ${T.map(([t, p, m]) => `${m} par ${[...t].join(", ")} à ${p}`).join(" ; ")}. Coût total : ${total} dinars, soit ${n(total / v)} en moyenne. Le dernier mètre cube coûte ${T.at(-1)[1]} dinars.`;
  };
  $("es-v").addEventListener("input", dessiner); new ResizeObserver(dessiner).observe(svg.parentNode);
}
