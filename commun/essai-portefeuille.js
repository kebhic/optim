/* Essai de la gestion de projet, chapitre 9 : composer un portefeuille de projets sous un budget. */
{
  const $ = i => document.getElementById(i), svg = $("es-svg"), P = ["Santé", "Piscine", "Théâtre", "Bibliothèque", "Marché", "Route"], C = [40, 50, 40, 20, 20, 10], V = [58, 69, 59, 25, 32, 17], S = (m, d) => d.reduce((s, x, i) => s + (m >> i & 1 ? x : 0), 0), noms = m => P.filter((_, i) => m >> i & 1).map(x => x.toLowerCase()).join(", ");
  $("es-p").innerHTML = P.map((p, i) => `<label for="es-p${i}"><input type="checkbox" id="es-p${i}"${i === 1 || i === 4 ? " checked" : ""}> ${i === 3 ? "Biblioth." : p}${"\u00a0"}${C[i]}</label>`).join("");
  const dessiner = () => {
    const B = +$("es-b").value, m = P.reduce((s, _, i) => s + ($("es-p" + i).checked ? 1 << i : 0), 0), c = S(m, C), v = S(m, V), W = svg.clientWidth, X = q => 12 + (W - 24) * q / 180, trop = c > B; let k = 0, g = "", best = 0;
    for (let q = 1; q < 64; q++) if (S(q, C) <= B && S(q, V) > S(best, V)) best = q;
    P.forEach((p, i) => { if (m >> i & 1) { const w = X(k + C[i]) - X(k); g += `<rect x="${(X(k) + 1).toFixed(1)}" y="34" width="${(w - 2).toFixed(1)}" height="46" fill="var(--domaine)" fill-opacity="${trop ? .3 : .9}"/><text x="${(X(k) + w / 2).toFixed(1)}" y="63" text-anchor="middle" style="fill:var(--${trop ? "texte" : "fond"})">${w > 95 ? p : p[0]}</text>`; k += C[i]; } });
    svg.setAttribute("height", 128); svg.setAttribute("viewBox", `0 0 ${W} 128`); $("es-bo").textContent = B;
    svg.innerHTML = g + `<path d="M${X(0)} 81H${X(180).toFixed(1)}" stroke="var(--texte2)" stroke-width="1.5"/><path d="M${X(B).toFixed(1)} 24V88" stroke="var(--erreur)" stroke-width="3"/><text x="${Math.min(Math.max(X(B), 45), W - 45).toFixed(1)}" y="17" text-anchor="middle" style="fill:var(--erreur)">budget ${B}</text>` + [0, 40, 80, 120, 160].map(q => `<text x="${X(q).toFixed(1)}" y="101" text-anchor="middle">${q}</text>`).join("") + `<text x="${W / 2}" y="122" text-anchor="middle" style="fill:var(--texte2)">millions de dinars</text>`;
    const M = S(best, V); $("es-lu").textContent = trop ? `Ce portefeuille coûte ${c}. Il dépasse le budget de ${c - B}. Enlevez un projet.` : `Ce portefeuille coûte ${c} et vaut ${v}. ` + (v === M ? "Personne ne peut faire mieux avec ce budget." : `On peut faire mieux : ${noms(best)}, pour une valeur de ${M}.`);
  };
  P.forEach((_, i) => $("es-p" + i).addEventListener("change", dessiner)); $("es-b").addEventListener("input", dessiner); new ResizeObserver(dessiner).observe(svg.parentNode);
}
