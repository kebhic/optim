/* Essai de la programmation linéaire, chapitre 1 : trois produits, trois ressources. */
{
  const $ = i => document.getElementById(i), svg = $("es-svg"), R = [...document.querySelectorAll("#essai input")], A = [[1, 2, 1], [1, 3, 2], [1, 3, 1]], B = [40, 70, 80], G = [4, 9, 6], N = ["Tomates", "Cuisson", "Boîtes"], M = ["des tomates", "des heures de cuisson", "des heures de mise en boîte"];
  const dessiner = () => {
    const x = R.map(r => +r.value), u = A.map(a => a.reduce((s, q, j) => s + q * x[j], 0)), g = G.reduce((s, q, j) => s + q * x[j], 0), W = svg.clientWidth, x0 = 78, L = W - x0 - 4, h = 158, trop = u.map((v, i) => v > B[i] ? M[i] : "").filter(Boolean);
    R.forEach(r => r.previousElementSibling.textContent = r.value); svg.setAttribute("height", h); svg.setAttribute("viewBox", `0 0 ${W} ${h}`);
    svg.innerHTML = u.map((v, i) => {
      const y = 4 + 38 * i, p = Math.min(v / B[i], 1), o = v > B[i];
      return `<text x="${x0 - 10}" y="${y + 21}" text-anchor="end">${N[i]}</text><rect x="${x0}" y="${y}" width="${(L * p).toFixed(1)}" height="30" fill="var(${o ? "--erreur" : "--domaine"})" fill-opacity="${o ? .45 : .6}"/><rect x="${x0}" y="${y}" width="${L}" height="30" fill="none" stroke="var(--texte)" stroke-width="1.5"/><text x="${x0 + 10}" y="${y + 21}">${v} sur ${B[i]}</text>`;
    }).join("") + `<text x="${x0 - 10}" y="141" text-anchor="end">Gain</text><rect x="${x0}" y="122" width="${(L * Math.min(g / 220, 1)).toFixed(1)}" height="30" fill="var(${trop.length ? "--texte2" : g == 220 ? "--optimum" : "--domaine"})" fill-opacity="${trop.length ? .3 : g == 220 ? 1 : .6}"/><text x="${x0 + 10}" y="142"${g == 220 && !trop.length ? ' style="fill:var(--suropt)"' : ""}>${g}</text>`;
    const c = x[1];
    $("es-lu").textContent = trop.length ? `Ce plan est impossible : il manque ${trop.join(", ").replace(/, ([^,]*)$/, " et $1")}.` : g == 220 ? "C’est le meilleur plan : 10 lots de jus et 30 de sauce." : `Ce plan est réalisable. Il rapporte ${220 - g} de moins que le meilleur.` + (c ? ` Le concentré en fait perdre ${c}.` : "");
  };
  R.forEach(r => r.addEventListener("input", dessiner)); new ResizeObserver(dessiner).observe(svg.parentNode);
}
