/* Essai de l'introduction, chapitre 2 : le temps du fromage change, le plan aussi. */
{
  const $ = i => document.getElementById(i), svg = $("es-svg"), r = $("es-q"), n = x => x.toLocaleString("fr"), hm = m => `${Math.floor(m / 60)} h${m % 60 ? " " + String(m % 60).padStart(2, "0") : ""}`;
  const dessiner = () => {
    const b = +r.value; let m = [0, 0, 0]; for (let y = 0; y <= 20; y++) { const x = Math.min(40 - 2 * y, Math.floor((840 - b * y) / 15)); if (x >= 0 && 300 * x + 800 * y > m[0]) m = [300 * x + 800 * y, x, y]; }
    const W = svg.clientWidth, h = 126, p = (W - 6) / 1100;
    svg.setAttribute("height", h); svg.setAttribute("viewBox", `0 0 ${W} ${h}`);
    svg.innerHTML = [["Plan du chapitre 1", 24, 8], ["Meilleur plan", m[1], m[2]]].map(([nom, x, y], j) => {
      const t = 20 + j * 60, U = 15 * x * p, Z = Math.min((15 * x + b * y) * p, W - 4), L = 840 * p;
      return `<text x="2" y="${t - 6}">${nom} : ${hm(15 * x + b * y)}</text><rect x="2" y="${t}" width="${U.toFixed(1)}" height="26" fill="var(--domaine)" fill-opacity=".7"/><rect x="${(2 + U).toFixed(1)}" y="${t}" width="${(Z - U).toFixed(1)}" height="26" fill="var(--texte2)" fill-opacity=".55"/>` + (Z > L + .5 ? `<rect x="${(2 + L).toFixed(1)}" y="${t}" width="${(Z - L).toFixed(1)}" height="26" fill="var(--erreur)" fill-opacity=".85"/>` : "") + `<rect x="2" y="${t}" width="${L.toFixed(1)}" height="26" fill="none" stroke="var(--texte)" stroke-width="1.5"/>`;
    }).join("");
    $("es-v").textContent = b; const d = 360 + 8 * b - 840;
    $("es-lu").textContent = `Meilleur plan : ${m[1]} yaourt et ${m[2]} fromage, ${n(m[0])} DA. ` + (d > 0 ? `Le plan du chapitre 1 dépasse les 14 heures de ${d} minutes.` : m[1] == 24 ? "C’est aussi le plan du chapitre 1." : `Le plan du chapitre 1 est possible, mais il ne rapporte que ${n(13600)} DA.`);
  };
  r.addEventListener("input", dessiner); new ResizeObserver(dessiner).observe(svg.parentNode);
}
