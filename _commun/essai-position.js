/* Essai du chapitre 4 : la position de stock et le dépôt pour un délai choisi. 4 sacs par jour, commandes de 200. */
{
  const svg = document.getElementById("es-svg"), r = document.getElementById("es-q"), d = 4, Q = 200, T = 50, J = 200;
  const dessiner = () => {
    const L = +r.value, p = d * L, m = Math.ceil(L / T) - 1, W = svg.clientWidth, h = 300, max = 820;
    const X = t => 42 + t / J * (W - 60), Y = q => 262 - q / max * 236, c = a => a.map(z => X(z[0]).toFixed(1) + "," + Y(z[1]).toFixed(1)).join(" ");
    const P = [], S = [[0, p - m * Q]]; for (let i = 0; i < J / T; i++) P.push([i * T, p], [i * T, p + Q]); P.push([J, p]);
    for (let t = L - m * T; t < J; t += T) S.push([t, 0], [t, Q]); const z = S.at(-1); S.push([J, z[1] - d * (J - z[0])]);
    const a = L + T <= J ? T : 0;
    svg.setAttribute("height", h); svg.setAttribute("viewBox", `0 0 ${W} ${h}`);
    svg.innerHTML = `<polygon points="${X(0)},${Y(0)} ${c(S)} ${X(J)},${Y(0)}" fill="var(--domaine)" fill-opacity=".18"/><line x1="${X(0)}" x2="${X(J)}" y1="${Y(p)}" y2="${Y(p)}" class="z-obj"/><polyline points="${c(P)}" fill="none" stroke="var(--texte2)" stroke-width="2"/><polyline points="${c(S)}" fill="none" stroke="var(--domaine)" stroke-width="3"/><line x1="${X(0)}" x2="${X(0)}" y1="16" y2="${Y(0)}" class="z-axe"/><line x1="${X(0)}" x2="${X(J)}" y1="${Y(0)}" y2="${Y(0)}" class="z-axe"/>`
      + `<circle cx="${X(a)}" cy="${Y(p)}" r="5.5" fill="var(--texte)"/><circle cx="${X(a + L)}" cy="${Y(0)}" r="5.5" fill="var(--domaine)"/><text x="36" y="${Y(0) + 5}" text-anchor="end">0</text>` + (Math.abs(p - Q) > 60 ? `<text x="36" y="${Y(Q) + 5}" text-anchor="end">200</text>` : "") + `<text x="${X(J)}" y="${Y(p + Q) - 8 < 14 ? 14 : Y(p + Q) - 8}" text-anchor="end">position</text><text x="${X(a)}" y="${Y(0) + 20}" text-anchor="${a ? "middle" : "start"}">commande</text><text x="${X(a + L)}" y="${Y(0) + 34}" text-anchor="middle">livraison</text>`;
    document.getElementById("es-v").textContent = L;
    document.getElementById("es-lu").textContent = `Commander quand la position atteint ${p} sacs : ${p - m * Q} au dépôt` + (m ? ` et ${m} commande${m > 1 ? "s" : ""} en route.` : ", aucune commande en route.");
  };
  r.addEventListener("input", dessiner); new ResizeObserver(dessiner).observe(svg.parentNode);
}
