/* Essai du chapitre 6 : le risque de rupture pour un point de commande choisi. Moyenne 60 sacs, écart-type racine de 60, 200 sacs par commande. */
{
  const svg = document.getElementById("es-svg"), r = document.getElementById("es-q"), m = 60, s = Math.sqrt(60), f = z => Math.exp(-z * z / 2) / Math.sqrt(2 * Math.PI), a = 34, b = 90, n = (x, k) => x.toLocaleString("fr", { minimumFractionDigits: k, maximumFractionDigits: k });
  const rep = z => { let t = .5; const N = 400, h = z / N; for (let i = 0; i < N; i++) t += h / 6 * (f(i * h) + 4 * f((i + .5) * h) + f((i + 1) * h)); return t; };
  const dessiner = () => {
    const q = +r.value, z = (q - m) / s, p = rep(z), g = s * (f(z) - z * (1 - p)), W = svg.clientWidth, h = 230, X = x => 12 + (x - a) / (b - a) * (W - 24), Y = v => 196 - v * 430;
    const c = (u, v) => { const o = []; for (let i = 0; i <= 80; i++) { const x = u + (v - u) * i / 80; o.push(X(x).toFixed(1) + "," + Y(f((x - m) / s)).toFixed(1)); } return o.join(" "); };
    svg.setAttribute("height", h); svg.setAttribute("viewBox", `0 0 ${W} ${h}`);
    svg.innerHTML = `<polygon points="${X(a)},${Y(0)} ${c(a, q)} ${X(q)},${Y(0)}" fill="var(--domaine)" fill-opacity=".2"/><polygon points="${X(q)},${Y(0)} ${c(q, b)} ${X(b)},${Y(0)}" fill="var(--erreur)" fill-opacity=".75"/><polyline points="${c(a, b)}" fill="none" stroke="var(--domaine)" stroke-width="3"/><line x1="${X(a)}" x2="${X(b)}" y1="${Y(0)}" y2="${Y(0)}" class="z-axe"/><line x1="${X(q)}" x2="${X(q)}" y1="14" y2="${Y(0)}" class="z-axe"/><text x="${X(q)}" y="${Y(0) + 20}" text-anchor="middle">${q}</text>` + (Math.abs(q - m) > 4 ? `<text x="${X(m)}" y="${Y(0) + 20}" text-anchor="middle">60</text>` : "");
    document.getElementById("es-v").textContent = q;
    document.getElementById("es-lu").textContent = `Cycles sans rupture : ${p > .9995 ? "plus de 99,9" : n(100 * p, 1)} %. Demande servie : ${g < .01 ? "plus de 99,99" : n(100 * (1 - g / 200), 2)} %. ` + (q > m ? `Réserve : ${q - m} sac${q - m > 1 ? "s" : ""}, soit ${n(300 * (q - m), 0)} DA par an.` : q < m ? `Il manque déjà ${m - q} sac${m - q > 1 ? "s" : ""} pour un délai moyen.` : "Aucune réserve.");
  };
  r.addEventListener("input", dessiner); new ResizeObserver(dessiner).observe(svg.parentNode);
}
