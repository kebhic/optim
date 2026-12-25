/* Essai de l'introduction, chapitre 7 : le gain du yaourt change après la 20e caisse. */
{
  const $ = i => document.getElementById(i), svg = $("es-svg"), r = $("es-q"), n = x => Math.round(x).toLocaleString("fr"), F = x => Math.min((40 - x) / 2, (168 - 3 * x) / 14);
  const dessiner = () => {
    const g = +r.value, R = x => 300 * Math.min(x, 20) + g * Math.max(x - 20, 0) + 800 * F(x), M = x => Math.max(300, g) * Math.min(x, 20) + Math.min(300, g) * Math.max(x - 20, 0) + 800 * F(x), best = f => [0, 20, 28, 40].reduce((a, b) => f(b) > f(a) + 1e-6 ? b : a);
    const m = best(M), b = best(R), W = svg.clientWidth, h = 128, p = (W - 8) / 18000, L = [["Annoncé", M(m), "--texte2", .45], ["Réel", R(m), R(m) < M(m) - 1 ? "--erreur" : "--domaine", .7], ["Meilleur", R(b), "--optimum", 1]];
    svg.setAttribute("height", h); svg.setAttribute("viewBox", `0 0 ${W} ${h}`);
    svg.innerHTML = L.map(([s, v, c, o], k) => `<rect x="2" y="${4 + k * 41}" width="${(v * p).toFixed(1)}" height="34" fill="var(${c})" fill-opacity="${o}"/><text x="12" y="${26 + k * 41}"${k == 2 ? ' style="fill:var(--suropt)"' : ""}>${s} : ${n(v)} DA</text>`).join("");
    const pl = x => `${n(x)} yaourt et ${F(x).toLocaleString("fr", { maximumFractionDigits: 2 })} fromage`;
    $("es-v").textContent = g; $("es-lu").textContent = M(m) - R(m) < 1 ? `Le modèle à deux morceaux est correct : ${pl(m)}.` : `Le solveur triche. Il propose ${pl(m)}. ` + (R(b) - R(m) < 1 ? "Son plan est bon, mais il annonce trop." : `Le meilleur plan est ${pl(b)}.`);
  };
  r.addEventListener("input", dessiner); new ResizeObserver(dessiner).observe(svg.parentNode);
}
