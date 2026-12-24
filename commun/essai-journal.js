/* Essai du chapitre 7 : le profit moyen du kiosque selon la commande. Demande normale, moyenne 100, écart-type 20 ; achat 20, vente 50, reprise 10. */
{
  const svg = document.getElementById("es-svg"), r = document.getElementById("es-q"), f = z => Math.exp(-z * z / 2) / Math.sqrt(2 * Math.PI), n = x => Math.round(x).toLocaleString("fr");
  const rep = z => { let t = .5; const N = 200, h = z / N; for (let i = 0; i < N; i++) t += h / 6 * (f(i * h) + 4 * f((i + .5) * h) + f((i + 1) * h)); return t; };
  const manque = q => { const z = (q - 100) / 20; return 20 * (f(z) - z * (1 - rep(z))); }, profit = q => 40 * (100 - manque(q)) - 10 * q, C = [], M = 113;
  for (let q = 60; q <= 160; q++) C.push([q, profit(q)]);
  const dessiner = () => {
    const q = +r.value, p = profit(q), l = manque(q), W = svg.clientWidth, h = 240, X = x => 50 + (x - 60) / 100 * (W - 70), Y = v => 204 - (v - 1700) * .145;
    svg.setAttribute("height", h); svg.setAttribute("viewBox", `0 0 ${W} ${h}`);
    svg.innerHTML = [2000, 2500, 3000].map(v => `<text x="44" y="${Y(v) + 5}" text-anchor="end">${n(v)}</text>`).join("") + (W < 420 ? [60, 85, 110, 135, 160] : [60, 80, 100, 120, 140, 160]).map(v => `<text x="${X(v)}" y="226" text-anchor="middle">${v}</text>`).join("")
      + `<line x1="${X(60)}" x2="${X(60)}" y1="0" y2="204" class="z-axe"/><line x1="${X(60)}" x2="${X(160)}" y1="204" y2="204" class="z-axe"/><polyline points="${C.map(z => X(z[0]).toFixed(1) + "," + Y(z[1]).toFixed(1)).join(" ")}" fill="none" stroke="var(--domaine)" stroke-width="3"/><line x1="${X(q)}" x2="${X(q)}" y1="${Y(p)}" y2="204" class="z-obj"/><circle cx="${X(q)}" cy="${Y(p)}" r="7" fill="var(--${q === M ? "optimum" : "texte"})" stroke="var(--texte)" stroke-width="1.5"/>`;
    document.getElementById("es-v").textContent = q;
    const e = Math.round(profit(M) - p), s = Math.round(100 * (1 - rep((q - 100) / 20)));
    document.getElementById("es-lu").textContent = `Profit moyen : ${n(p)} DA par jour. Il reste en moyenne ${n(q - 100 + l)} journa${Math.round(q - 100 + l) > 1 ? "ux" : "l"}, et tout est vendu ${s < 1 ? "moins de 1" : s} % des jours. ` + (e < 1 ? "C’est le meilleur choix." : `C’est ${n(e)} DA de moins que le meilleur choix.`);
  };
  r.addEventListener("input", dessiner); new ResizeObserver(dessiner).observe(svg.parentNode);
}
