/* Essai de l'introduction, chapitre 5 : la probabilité d'une petite demande change le meilleur plan. */
{
  const $ = i => document.getElementById(i), svg = $("es-svg"), r = $("es-q"), n = x => Math.round(x).toLocaleString("fr");
  const dessiner = () => {
    const q = +r.value / 100, G = [0, 1, 2, 3, 4, 5, 6].map(y => 300 * (40 - 2 * y) + 800 * (q * Math.min(y, 2) + (1 - q) * y)), m = Math.max(...G), B = G.map(g => m - g < 1e-6);
    const W = svg.clientWidth, h = 210, w = W / 7, Y = g => 176 - (g - 8000) * .028;
    svg.setAttribute("height", h); svg.setAttribute("viewBox", `0 0 ${W} ${h}`);
    svg.innerHTML = G.map((g, y) => `<rect x="${(y * w + 4).toFixed(1)}" y="${Y(g).toFixed(1)}" width="${(w - 8).toFixed(1)}" height="${(176 - Y(g)).toFixed(1)}" fill="var(${B[y] ? "--optimum" : "--domaine"})"${B[y] ? "" : ' fill-opacity=".6"'}/><text x="${((y + .5) * w).toFixed(1)}" y="${(Y(g) - 6).toFixed(1)}" text-anchor="middle"${W < 420 ? ' style="font-size:11px"' : ""}>${n(g)}</text><text x="${((y + .5) * w).toFixed(1)}" y="196" text-anchor="middle">${y}</text>`).join("");
    $("es-v").textContent = r.value; const k = B.filter(Boolean).length, b = B.indexOf(true);
    $("es-lu").textContent = k > 1 ? "À 25 chances sur 100, tous les plans de 2 à 6 caisses de fromage se valent." : `Meilleur en moyenne : ${b} caisses de fromage et ${40 - 2 * b} de yaourt, ${n(m)} DA.`;
  };
  r.addEventListener("input", dessiner); new ResizeObserver(dessiner).observe(svg.parentNode);
}
