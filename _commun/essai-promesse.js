/* Essai de la gestion de projet, chapitre 4 : choisir une date et lire la chance de la tenir.
   Un million de projets simulés (figures_04.py, tirer), rangés par quart de semaine à partir de 14, en dix-millièmes. */
{
  const $ = i => document.getElementById(i), svg = $("es-svg"), B = [0, 0, 0, 0, 0, 2, 6, 15, 37, 70, 123, 191, 280, 379, 479, 568, 642, 701, 736, 743, 726, 693, 638, 577, 506, 430, 355, 287, 225, 176, 129, 95, 68, 46, 30, 20, 13, 7, 4, 2, 1, 1, 0, 0], S = B.reduce((a, b) => a + b);
  const fr = v => String(v).replace(".", ","), pc = p => p < .5 ? "moins de 1 %" : p > 99.5 ? "plus de 99 %" : `${Math.round(p)} %`;
  const phi = z => { const t = 1 / (1 + .2316419 * Math.abs(z)), q = Math.exp(-z * z / 2) * .39894228 * t * (.31938153 + t * (-.356563782 + t * (1.781477937 + t * (-1.821255978 + t * 1.330274429)))); return z > 0 ? 1 - q : q; };
  const dessiner = () => {
    const d = +$("es-d").value, k = Math.round((d - 14) * 4), p = 100 * B.slice(0, k).reduce((a, b) => a + b, 0) / S, n = 100 * phi((d - 19) / Math.sqrt(58 / 36)), W = svg.clientWidth, H = 236, X = v => 14 + (W - 28) * (v - 14.5) / 10, h = X(.25) - X(0), jour = new Date(Date.UTC(2027, 0, 3 + Math.round(7 * d))).toLocaleDateString("fr-FR", { day: "numeric", month: "long", timeZone: "UTC" });
    $("es-do").textContent = fr(d); $("es-d").setAttribute("aria-valuetext", `${fr(d)} semaines`); svg.setAttribute("height", H); svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    svg.innerHTML = B.map((v, i) => v ? `<rect x="${(X(14 + i / 4) + .5).toFixed(1)}" y="${(200 - v * .22).toFixed(1)}" width="${(h - 1).toFixed(1)}" height="${(v * .22).toFixed(1)}" fill="var(--${i < k ? "domaine" : "erreur"})" fill-opacity="${i < k ? .75 : .55}"/>` : "").join("") + `<path d="M${X(14.5)} 200H${X(24.5).toFixed(1)}" stroke="var(--texte2)" stroke-width="1.5"/><path d="M${X(d).toFixed(1)} 24V206" stroke="var(--texte)" stroke-width="2.5"/><text x="${Math.min(W - 48, Math.max(48, X(d))).toFixed(1)}" y="16" text-anchor="middle" style="font-weight:600">${pc(p)}</text>` + [15, 16, 17, 18, 19, 20, 21, 22, 23, 24].map(v => `<text x="${X(v).toFixed(1)}" y="224" text-anchor="middle">${v}</text>`).join("");
    $("es-lu").textContent = `On annonce le ${jour}, après ${fr(d)} semaines. Chance de tenir la date : ${pc(p)} selon la simulation, ${pc(n)} selon le calcul PERT. ` + (p < 50 ? "Le retard est plus probable que la réussite." : p < 90 ? `Le projet est en retard à peu près une fois sur ${Math.round(100 / (100 - p))}.` : "La promesse est prudente.");
  };
  $("es-d").addEventListener("input", dessiner); new ResizeObserver(dessiner).observe(svg.parentNode);
}
