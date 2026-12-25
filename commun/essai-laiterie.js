/* Essai de l'introduction, chapitre 1 : composer un plan pour la laiterie. */
{
  const $ = i => document.getElementById(i), svg = $("es-svg"), a = $("es-q"), b = $("es-f"), n = x => x.toLocaleString("fr", { maximumFractionDigits: 2 });
  const dessiner = () => {
    const x = +a.value, y = +b.value, W = svg.clientWidth, h = 104, d = 62, p = (W - d - 4) / 1.7;
    svg.setAttribute("height", h); svg.setAttribute("viewBox", `0 0 ${W} ${h}`);
    svg.innerHTML = [["Lait", x, 2 * y, 40], ["Travail", x, 4 * y, 56]].map(([nom, u, v, m], j) => {
      const t = 8 + j * 48, U = Math.min(u / m, 1.7) * p, Z = Math.min((u + v) / m, 1.7) * p;
      return `<text x="${d - 8}" y="${t + 20}" text-anchor="end">${nom}</text><rect x="${d}" y="${t}" width="${U.toFixed(1)}" height="29" fill="var(--domaine)" fill-opacity=".7"/><rect x="${(d + U).toFixed(1)}" y="${t}" width="${(Z - U).toFixed(1)}" height="29" fill="var(--texte2)" fill-opacity=".55"/>` + (Z > p ? `<rect x="${(d + p).toFixed(1)}" y="${t}" width="${(Z - p).toFixed(1)}" height="29" fill="var(--erreur)" fill-opacity=".85"/>` : "") + `<rect x="${d}" y="${t}" width="${p.toFixed(1)}" height="29" fill="none" stroke="var(--texte)" stroke-width="1.5"/>`;
    }).join("");
    $("es-v").textContent = x; $("es-w").textContent = y;
    const l = 40 - x - 2 * y, q = 56 - x - 4 * y, g = 300 * x + 800 * y, r = [l < 0 && `${n(-6 * l)} litres de lait`, q < 0 && `${n(-q / 4)} h de travail`].filter(Boolean);
    $("es-lu").textContent = r.length ? `Impossible : il manque ${r.join(" et ")}.` : `Possible. Gain : ${n(g)} DA. ${l + q ? `Il reste ${n(6 * l)} litre${6 * l > 1 ? "s" : ""} et ${n(q / 4)} h.` : "Tout est utilisé."}` + (g == 13600 ? " C’est le meilleur plan." : ` Il manque ${n(13600 - g)} DA pour atteindre la limite.`);
  };
  for (const r of [a, b]) r.addEventListener("input", dessiner); new ResizeObserver(dessiner).observe(svg.parentNode);
}
