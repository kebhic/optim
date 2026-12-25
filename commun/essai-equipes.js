/* Essai de l'introduction, chapitre 3 : organiser les arrivées d'un service d'urgence. */
{
  const $ = i => document.getElementById(i), svg = $("es-svg"), R = [...document.querySelectorAll("#essai input")], N = [3, 2, 6, 9, 7, 4];
  const dessiner = () => {
    const x = R.map(r => +r.value), p = N.map((_, k) => x[k] + x[(k + 5) % 6]), W = svg.clientWidth, h = 190, w = (W - 26) / 6, u = 8, yb = 164; let manque = 0;
    R.forEach(r => r.previousElementSibling.textContent = r.value); svg.setAttribute("height", h); svg.setAttribute("viewBox", `0 0 ${W} ${h}`);
    svg.innerHTML = N.map((n, k) => {
      const X = 24 + k * w, b = Math.min(p[k], n), m = n - b; manque += m;
      return `<rect x="${(X + 3).toFixed(1)}" y="${yb - b * u}" width="${(w - 6).toFixed(1)}" height="${b * u}" fill="var(--domaine)" fill-opacity=".7"/>` + (p[k] > n ? `<rect x="${(X + 3).toFixed(1)}" y="${yb - p[k] * u}" width="${(w - 6).toFixed(1)}" height="${(p[k] - n) * u}" fill="var(--texte2)" fill-opacity=".5"/>` : "") + (m ? `<rect x="${(X + 3).toFixed(1)}" y="${yb - n * u}" width="${(w - 6).toFixed(1)}" height="${m * u}" fill="none" stroke="var(--erreur)" stroke-width="2" stroke-dasharray="4 3"/>` : "") + `<text x="${(X + w / 2).toFixed(1)}" y="184" text-anchor="middle">${4 * k} h</text>`;
    }).join("") + `<line x1="24" y1="${yb}" x2="${W}" y2="${yb}" stroke="var(--texte)"/>`;
    const t = x.reduce((a, b) => a + b, 0);
    $("es-lu").textContent = `${t} personne${t > 1 ? "s" : ""}. ` + (manque ? `Il manque encore ${manque} présence${manque > 1 ? "s" : ""}.` : t == 16 ? "Tous les besoins sont couverts : c’est le minimum." : "Tous les besoins sont couverts, mais on peut faire mieux.");
  };
  R.forEach(r => r.addEventListener("input", dessiner)); new ResizeObserver(dessiner).observe(svg.parentNode);
}
