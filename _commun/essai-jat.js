/* Essai du chapitre 10 : le stock d'une année quand une commande coûte de moins en moins cher. */
{
  const svg = document.getElementById("es-svg"), r = document.getElementById("es-q"), V = [5000, 2500, 1250, 800, 400, 200, 100, 50], n = x => Math.round(x).toLocaleString("fr");
  const dessiner = () => {
    const K = V[+r.value], Q = Math.sqrt(8 * K), W = svg.clientWidth, h = 176, X = j => 44 + j * (W - 58) / 300, Y = v => 142 - v * .6; let p = [[0, Q]];
    svg.setAttribute("height", h); svg.setAttribute("viewBox", `0 0 ${W} ${h}`);
    for (let j = Q / 4; j <= 300.01; j += Q / 4) p.push([j, 0], [j, Q]); const d = p.at(-2)[0]; if (d > 299.9) p.pop(); else p.push([300, Q - 4 * (300 - d)]);
    svg.innerHTML = `<polyline points="${X(0)},12 ${X(0)},${Y(0)} ${X(300)},${Y(0)}" fill="none" stroke="var(--texte)"/><polyline points="${p.map(([a, b]) => X(a).toFixed(1) + "," + Y(b).toFixed(1)).join(" ")}" fill="none" stroke="var(--domaine)" stroke-width="2"/>` + [0, 100, 200].map(v => `<text x="38" y="${Y(v) + 5}" text-anchor="end">${v}</text>`).join("") + (W < 450 ? [0, 100, 300] : [0, 100, 200, 300]).map(v => `<text x="${X(v)}" y="162" text-anchor="${v < 300 ? "middle" : "end"}">${v}${v < 300 ? "" : " jours"}</text>`).join("");
    const c = 300 * Q, e = 6000 * Math.log(5000 / K); document.getElementById("es-v").textContent = n(K); r.setAttribute("aria-valuetext", n(K) + " dinars");
    document.getElementById("es-lu").textContent = `Lots de ${n(Q)} sacs, ${n(1200 / Q)} commandes par an. Commandes et stock\u00a0: ${n(c)} DA. Effort\u00a0: ${n(e)} DA. Total\u00a0: ${n(c + e)} DA.` + (K == 200 ? " C’est le minimum." : "");
  };
  r.addEventListener("input", dessiner); new ResizeObserver(dessiner).observe(svg.parentNode);
}
