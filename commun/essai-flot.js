/* Essai des graphes, chapitre 4 : changer la capacité d'un tuyau, et voir le flot maximal et une plus petite coupe. */
{
  const $ = i => document.getElementById(i), svg = $("es-svg"), C = { RA: 5, RB: 9, AC: 7, BC: 3, AD: 3, BE: 6, CD: 5, CE: 4, DH: 9, EH: 2 }, P = { R: [0, 1], A: [1, 0], B: [1, 2], C: [2, 1], D: [3, 0], E: [3, 2], H: [4, 1] }, inv = e => e[1] + e[0];
  const flot = c => {
    const r = {}; for (const e in c) { r[e] = c[e]; r[inv(e)] ??= 0; }
    for (let v = 0; ;) {
      const T = ["R"]; for (const p of T) for (const e in r) if (e[0] == p.at(-1) && r[e] > 0 && !T.some(q => q.at(-1) == e[1])) T.push(p + e[1]);
      const t = T.find(q => q.at(-1) == "H"); if (!t) return [v, r, T.map(q => q.at(-1))];
      const A = [...t].slice(1).map((b, i) => t[i] + b), m = Math.min(...A.map(e => r[e])); for (const e of A) { r[e] -= m; r[inv(e)] += m; } v += m;
    }
  };
  const dessiner = () => {
    const x = $("es-x").value, c = { ...C, [x]: +$("es-c").value }, [v, r, S] = flot(c), coupe = Object.keys(C).filter(e => S.includes(e[0]) && !S.includes(e[1])), W = svg.clientWidth, H = 260, R = W > 500 ? 19 : 14, X = a => R + 4 + (W - 2 * R - 8) * P[a][0] / 4, Y = a => 34 + 95 * P[a][1], l = W > 500 ? 44 : 34;
    $("es-co").textContent = c[x]; svg.setAttribute("height", H); svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    svg.innerHTML = Object.keys(C).map(e => {
      const f = c[e] - r[e], a = [X(e[0]), Y(e[0])], b = [X(e[1]), Y(e[1])], u = Math.hypot(b[0] - a[0], b[1] - a[1]), d = [(b[0] - a[0]) / u, (b[1] - a[1]) / u], q = [b[0] - d[0] * (R + 2), b[1] - d[1] * (R + 2)], z = [q[0] - d[0] * 11, q[1] - d[1] * 11], k = coupe.includes(e) ? "erreur" : f ? "domaine" : "texte2", m = [a[0] + (b[0] - a[0]) * .46, a[1] + (b[1] - a[1]) * .46];
      return `<path d="M${a}L${z}" stroke="var(--${k})" stroke-width="${f || k == "erreur" ? 5 : 2}"${f ? "" : ' stroke-dasharray="6 5"'}/><polygon points="${q} ${z[0] - d[1] * 7},${z[1] + d[0] * 7} ${z[0] + d[1] * 7},${z[1] - d[0] * 7}" fill="var(--${k})"/><rect x="${m[0] - l / 2}" y="${m[1] - 11}" width="${l}" height="22" fill="var(--fond)"/><text x="${m[0]}" y="${m[1] + 5}" text-anchor="middle"${e == x ? ' style="font-weight:700"' : ""}>${f}/${c[e]}</text>`;
    }).join("") + Object.keys(P).map(a => `<circle cx="${X(a)}" cy="${Y(a)}" r="${R}" fill="var(--${S.includes(a) ? "texte" : "domaine"})"/><text x="${X(a)}" y="${Y(a) + 5}" text-anchor="middle" style="fill:var(--fond);font-weight:600">${a}</text>`).join("");
    $("es-lu").textContent = `Le flot maximal est ${v}. ` + (v == 10 ? "Il ne change pas. " : v > 10 ? `Il gagne ${v - 10}. ` : `Il perd ${10 - v}. `) + `Une plus petite coupe : ${coupe.map(e => `${e} ${c[e]}`).join(", ")}.`;
  };
  $("es-x").addEventListener("change", () => { $("es-c").value = C[$("es-x").value]; dessiner(); }); $("es-c").addEventListener("input", dessiner);
  new ResizeObserver(dessiner).observe(svg.parentNode);
}
