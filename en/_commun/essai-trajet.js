/* Essai des graphes, chapitre 3 : fermer une route, et trouver le nouveau trajet le plus court (Dijkstra). */
{
  const $ = i => document.getElementById(i), svg = $("es-svg"), L = { RA: 9, RB: 6, AC: 1, BC: 3, AD: 8, BE: 3, CD: 5, CE: 7, DH: 2, EH: 9 }, P = { R: [0, 1], A: [1, 0], B: [1, 2], C: [2, 1], D: [3, 0], E: [3, 2], H: [4, 1] }, cle = (a, b) => a + b in L ? a + b : b + a;
  const trajet = (x, y, f) => {
    const d = { [x]: 0 }, av = {}, F = [];
    for (;;) {
      const u = Object.keys(d).filter(a => !F.includes(a)).sort((a, b) => d[a] - d[b])[0]; if (!u) break; F.push(u);
      for (const e in L) if (e != f && e.includes(u)) { const v = e.replace(u, ""), w = d[u] + L[e]; if (!(v in d) || w < d[v]) { d[v] = w; av[v] = u; } }
    }
    const t = [y]; while (t[0] != x) t.unshift(av[t[0]]); return [d[y], t];
  };
  const dessiner = () => {
    const x = $("es-x").value, y = $("es-y").value, f = $("es-f").value, [km, t] = trajet(x, y, f), avant = trajet(x, y, "")[0], pris = t.slice(1).map((b, i) => cle(t[i], b)), W = svg.clientWidth, H = 250, r = W > 500 ? 19 : 15, X = a => r + 4 + (W - 2 * r - 8) * P[a][0] / 4, Y = a => 32 + 92 * P[a][1];
    svg.setAttribute("height", H); svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    svg.innerHTML = Object.keys(L).map(e => { const k = pris.includes(e), a = [X(e[0]), Y(e[0])], b = [X(e[1]), Y(e[1])], m = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]; return `<path d="M${a}L${b}" stroke="var(--${e == f ? "erreur" : k ? "domaine" : "texte2"})" stroke-width="${k ? 6 : 2}"${k ? "" : ' stroke-dasharray="6 5"'}/><rect x="${m[0] - 13}" y="${m[1] - 11}" width="26" height="22" fill="var(--fond)"/>` + (e == f ? `<path d="M${m[0] - 8} ${m[1] - 8}l16 16m0-16l-16 16" stroke="var(--erreur)" stroke-width="4"/>` : `<text x="${m[0]}" y="${m[1] + 5}" text-anchor="middle">${L[e]}</text>`); }).join("") + Object.keys(P).map(a => `<circle cx="${X(a)}" cy="${Y(a)}" r="${r}" fill="var(--${t.includes(a) ? "domaine" : "texte2"})"/><text x="${X(a)}" y="${Y(a) + 5}" text-anchor="middle" style="fill:var(--fond);font-weight:600">${a}</text>`).join("");
    $("es-lu").textContent = x == y ? "Le départ et l’arrivée sont le même lieu : 0 km." : `Trajet : ${t.join(", ")}. Il mesure ${km} km. ` + (!f ? "Toutes les routes sont ouvertes." : km > avant ? `La fermeture de ${f} ajoute ${km - avant} km.` : `La fermeture de ${f} ne change pas la distance.`);
  };
  for (const i of ["es-x", "es-y", "es-f"]) $(i).addEventListener("change", dessiner);
  new ResizeObserver(dessiner).observe(svg.parentNode);
}
