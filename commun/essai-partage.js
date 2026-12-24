/* Essai du chapitre 5 : partager les commandes de l'année entre dix articles, une par une. */
{
  const svg = document.getElementById("es-svg"), r = document.getElementById("es-q"), nom = ["Ciment", "Fer", "Carrelage", "Peinture", "Briques", "Robinets", "Clous", "Colle", "Pinceaux", "Joints"], v = [1800, 900, 360, 225, 100, 64, 36, 16, 9, 4], n = x => Math.round(x).toLocaleString("fr");
  const dessiner = () => {
    const N = +r.value, k = v.map(() => 1);
    for (let i = v.length; i < N; i++) { const g = v.map((x, j) => x / k[j] / (k[j] + 1)); k[g.indexOf(Math.max(...g))]++; }
    const s = 1000 * v.reduce((a, x, j) => a + x / 2 / k[j], 0), e = 1000 * v.reduce((a, x) => a + x, 0) / 2 / (N / 10), W = svg.clientWidth, p = (W - 130) / 48, h = 10 * 25 + 6;
    svg.setAttribute("height", h); svg.setAttribute("viewBox", `0 0 ${W} ${h}`);
    svg.innerHTML = k.map((q, j) => `<text x="78" y="${j * 25 + 18}" text-anchor="end">${nom[j]}</text><rect x="86" y="${j * 25 + 5}" width="${(q * p).toFixed(1)}" height="17" fill="var(--domaine)"/><text x="${(92 + q * p).toFixed(1)}" y="${j * 25 + 18}">${q}</text>`).join("");
    document.getElementById("es-v").textContent = N;
    document.getElementById("es-lu").textContent = `Stock moyen : ${n(s)} DA. À parts égales, il serait de ${n(e)} DA` + (N > 10 ? `, soit ${Math.round(100 * (e / s - 1))} % de plus.` : ".");
  };
  r.addEventListener("input", dessiner); new ResizeObserver(dessiner).observe(svg.parentNode);
}
