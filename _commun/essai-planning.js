/* Essai de la programmation linéaire, chapitre 9 : composer le planning d'un magasin, cinq jours de travail puis deux de repos. */
{
  const $ = i => document.getElementById(i), svg = $("es-svg"), J = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"], B = [13, 11, 8, 11, 7, 11, 12], C = J.map((_, k) => $("es-" + k));
  const dessiner = () => {
    const x = C.map(c => +c.value), P = J.map((_, i) => [0, 1, 2, 3, 4].reduce((t, k) => t + x[(i - k + 7) % 7], 0)), N = x.reduce((a, b) => a + b, 0), W = svg.clientWidth, H = 230, m = Math.max(16, ...P), p = W / 7, l = Math.min(56, p * .62), Y = v => 200 - 168 * v / m, Q = J.map((j, i) => [j, B[i] - P[i]]).filter(q => q[1] > 0);
    x.forEach((v, k) => $("es-" + k + "o").textContent = v); svg.setAttribute("height", H); svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    svg.innerHTML = P.map((v, i) => { const c = p * (i + .5), ok = v >= B[i]; return `<rect x="${c - l / 2}" y="${Y(v)}" width="${l}" height="${200 - Y(v)}" fill="var(--${ok ? "domaine" : "erreur"})"/><path d="M${c - l / 2 - 5} ${Y(B[i])}h${l + 10}" stroke="var(--texte)" stroke-width="3"/><text x="${c}" y="${Y(Math.max(v, B[i])) - 8}" text-anchor="middle">${v}</text><text x="${c}" y="220" text-anchor="middle">${J[i].slice(0, 3)}</text>`; }).join("");
    $("es-lu").textContent = `${N} employé${N > 1 ? "s" : ""}. ` + (Q.length ? "Il manque du monde : " + Q.map(q => `${q[1]} le ${q[0]}`).join(", ") + "." : N == 16 ? "Tous les besoins sont couverts. C’est le meilleur total : avec 15, c’est impossible." : `Tous les besoins sont couverts. On peut faire mieux : ${N - 16} de moins.`);
  };
  C.forEach(c => c.addEventListener("input", dessiner)); new ResizeObserver(dessiner).observe(svg.parentNode);
}
