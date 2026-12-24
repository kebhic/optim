/* Essai du chapitre 8 : une année de stock avec un contrôle tous les R jours. Ventes de Poisson (4 par jour), toujours les mêmes ; délai de 15 jours. */
{
  const svg = document.getElementById("es-svg"), r = document.getElementById("es-q"), L = 15, J = 300, n = (x, k = 0) => x.toLocaleString("fr", { minimumFractionDigits: k, maximumFractionDigits: k });
  let g = 20; const alea = () => (g = (g * 16807) % 2147483647) / 2147483647, vente = () => { let k = 0, p = alea(); while (p > Math.exp(-4)) { k++; p *= alea(); } return k; };
  const V = Array.from({ length: J + 200 }, vente), res = m => 1.645 * 2 * Math.sqrt(m);
  const dessiner = () => {
    const R = +r.value, s = res(R + L), S = Math.ceil(4 * (R + L) + s), P = [], recu = {}, W = svg.clientWidth, h = 230, X = j => 42 + j / J * (W - 52), max = Math.max(260, 4 * R + 70), Y = q => 196 - q / max * 180;
    let st = S, pos = S, bas = 0, liv = 0;
    for (let j = 0; j < J + 200; j++) {
      const a = j - 200;
      if (recu[j]) { if (a >= 0) { liv++; bas += st < 0; P.push([a, st]); } st += recu[j]; }
      if (a >= 0) P.push([a, st]);
      if ((j - 200 + 10 * R) % R === 0) { recu[j + L] = S - pos; pos = S; }
      st -= V[j]; pos -= V[j]; if (a >= 0) P.push([a + 1, st]);
    }
    svg.setAttribute("height", h); svg.setAttribute("viewBox", `0 0 ${W} ${h}`);
    const c = P.map(z => X(z[0]).toFixed(1) + "," + Y(Math.max(z[1], -20)).toFixed(1)).join(" ");
    svg.innerHTML = `<polygon points="${X(0)},${Y(0)} ${c} ${X(J)},${Y(0)}" fill="var(--domaine)" fill-opacity=".18"/><polyline points="${c}" fill="none" stroke="var(--domaine)" stroke-width="2.5"/><line x1="${X(0)}" x2="${X(0)}" y1="8" y2="${Y(0)}" class="z-axe"/><line x1="${X(0)}" x2="${X(J)}" y1="${Y(0)}" y2="${Y(0)}" class="z-axe"/>` + [0, 100, 200].map(q => `<text x="36" y="${Y(q) + 5}" text-anchor="end">${q}</text>`).join("") + `<text x="${X(0)}" y="224">début de l’année</text><text x="${X(J)}" y="224" text-anchor="end">fin</text>`;
    document.getElementById("es-v").textContent = R;
    const C = R => 1.5e6 / R + 300 * (2 * R + res(R + L));
    document.getElementById("es-lu").textContent = `On revient à ${S} sacs, dont ${n(s, 1)} de réserve. Coût annuel moyen : ${n(C(R))} DA, contre 63 822 DA avec un suivi continu.` + (bas ? ` Cette année-là, ${bas} livraison${bas > 1 ? "s" : ""} sur ${liv} arrive${bas > 1 ? "nt" : ""} trop tard.` : " Cette année-là, aucune rupture.");
  };
  r.addEventListener("input", dessiner); new ResizeObserver(dessiner).observe(svg.parentNode);
}
