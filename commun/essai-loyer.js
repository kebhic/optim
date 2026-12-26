/* Essai de la gestion de projet, chapitre 6 : changer le coût d'une semaine et voir la durée la moins chère. */
{
  const $ = i => document.getElementById(i), svg = $("es-svg"), D = [13, 14, 15, 16, 17, 18], G = [215, 155, 105, 60, 30, 0];
  const dessiner = () => {
    const h = +$("es-h").value, C = D.map((d, i) => h * d + G[i]), m = Math.min(...C), B = D.filter((_, i) => C[i] == m), W = svg.clientWidth, H = 270, M = Math.max(...C), w = (W - 20) / 6, e = 190 / M;
    $("es-ho").textContent = h; svg.setAttribute("height", H); svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    svg.innerHTML = D.map((d, i) => { const x = 10 + w * i + w * .12, l = w * .76, a = h * d * e, b = G[i] * e, o = C[i] == m; return `<rect x="${x.toFixed(1)}" y="${(224 - a).toFixed(1)}" width="${l.toFixed(1)}" height="${a.toFixed(1)}" fill="var(--domaine)" fill-opacity="${o ? .75 : .35}"/><rect x="${x.toFixed(1)}" y="${(224 - a - b).toFixed(1)}" width="${l.toFixed(1)}" height="${b.toFixed(1)}" fill="var(--erreur)" fill-opacity="${o ? 1 : .6}"/><text x="${(x + l / 2).toFixed(1)}" y="${(216 - a - b).toFixed(1)}" text-anchor="middle"${o ? ' style="font-weight:600"' : ""}>${C[i]}</text><text x="${(x + l / 2).toFixed(1)}" y="244" text-anchor="middle"${o ? ' style="font-weight:600"' : ""}>${d}</text>`; }).join("") + `<path d="M4 224H${W - 4}" stroke="var(--texte2)" stroke-width="1.5"/><text x="${W / 2}" y="264" text-anchor="middle" style="fill:var(--texte2)">durée, en semaines</text>`;
    const r = B[0], k = D.indexOf(r), p = r > 13 ? G[k - 1] - G[k] : 0;
    $("es-lu").textContent = (B.length > 1 ? `Les durées ${B.slice(0, -1).join(", ")} et ${B.at(-1)} coûtent autant : ${m} milliers de dinars. ` : `La durée la moins chère est de ${r} semaines, pour ${m} milliers de dinars. `) + (r > 13 ? `Pour aller plus vite, la semaine suivante coûterait ${p}, et elle économiserait seulement ${h}.` : "On ne peut pas aller plus vite.");
  };
  $("es-h").addEventListener("input", dessiner); new ResizeObserver(dessiner).observe(svg.parentNode);
}
