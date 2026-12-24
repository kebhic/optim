/* Essai du chapitre 2 : le stock et le coût pour une taille de commande choisie. */
{
  const b = document.getElementById("essai"), svg = document.getElementById("es-svg"), r = document.getElementById("es-q"), D = +b.dataset.d, K = +b.dataset.k, H = +b.dataset.h;
  const n = v => Math.round(v).toLocaleString("fr"), E = Math.sqrt(2 * K * D / H), C = q => D * K / q + H * q / 2;
  const dessiner = () => {
    const q = +r.value, W = svg.clientWidth, pt = W < 520, h = pt ? 400 : 230; svg.setAttribute("height", h); svg.setAttribute("viewBox", `0 0 ${W} ${h}`);
    const w1 = pt ? W : W * .56, X = m => 42 + m / 12 * (w1 - 62), Y = s => 190 - s / 460 * 160, P = []; let t = 0; const T = q / D * 12;
    while (t < 12 - 1e-6) { P.push([t, q]); const u = Math.min(12, t + T); P.push([u, q - (u - t) / 12 * D]); t = u; }
    const L = P.map(p => X(p[0]).toFixed(1) + "," + Y(p[1]).toFixed(1)).join(" ");
    const x0 = pt ? 0 : w1 + 24, y0 = pt ? 215 : 0, lg = W - x0 - 4, max = C(60), B = (v, y, nom, c) => `<text x="${x0}" y="${y0 + y - 7}">${nom} : ${n(v)} DA</text><rect x="${x0}" y="${y0 + y}" width="${Math.max(2, v / max * lg)}" height="18" fill="var(--${c})"/>`;
    svg.innerHTML = `<polygon points="${X(0)},${Y(0)} ${L} ${X(12)},${Y(0)}" fill="var(--domaine)" fill-opacity=".18"/><polyline points="${L}" fill="none" stroke="var(--domaine)" stroke-width="2.5"/><line x1="${X(0)}" x2="${X(12)}" y1="${Y(q / 2)}" y2="${Y(q / 2)}" class="z-obj"/><line x1="${X(0)}" x2="${X(0)}" y1="16" y2="190" class="z-axe"/><line x1="${X(0)}" x2="${X(12)}" y1="190" y2="190" class="z-axe"/><text x="36" y="${Y(q) + 5}" text-anchor="end">${q}</text><text x="${X(12)}" y="209" text-anchor="end">12 mois</text>`
      + B(D * K / q, 40, "Commandes", "texte2") + B(H * q / 2, 96, "Garde", "texte2") + B(C(q), 152, "Total", q === E ? "optimum" : "domaine");
    document.getElementById("es-v").textContent = q;
    document.getElementById("es-lu").textContent = q === E ? "C’est la quantité économique : les deux coûts sont égaux." : `Soit ${(100 * (C(q) / C(E) - 1)).toLocaleString("fr", { maximumFractionDigits: 1 })} % de plus que le minimum.`;
  };
  r.addEventListener("input", dessiner); const ro = new ResizeObserver(dessiner); ro.observe(b);
}
