/* Essai du chapitre 9 : trois articles dans un dépôt de taille choisie. Le multiplicateur est cherché par dichotomie. */
{
  const svg = document.getElementById("es-svg"), r = document.getElementById("es-q"), A = [["Ciment", 1200, 5000, 300, .1, 200], ["Carrelage", 250, 4000, 200, .04, 100], ["Isolant", 160, 5000, 160, .16, 100]], n = (x, k = 0) => x.toLocaleString("fr", { minimumFractionDigits: k, maximumFractionDigits: k });
  const Q = l => A.map(a => Math.sqrt(2 * a[2] * a[1] / (a[3] + 2 * l * a[4]))), place = q => q.reduce((s, x, j) => s + x * A[j][4], 0), cout = q => q.reduce((s, x, j) => s + A[j][2] * A[j][1] / x + A[j][3] * x / 2, 0);
  const dessiner = () => {
    const S = +r.value; let a = 0, b = 1e5; if (S >= 40) b = 0; else for (let i = 0; i < 60; i++) { const m = (a + b) / 2; place(Q(m)) > S ? a = m : b = m; }
    const q = Q(b), W = svg.clientWidth, h = 132, p = (W - 190) / 200;
    svg.setAttribute("height", h); svg.setAttribute("viewBox", `0 0 ${W} ${h}`);
    svg.innerHTML = q.map((x, j) => { const y = 8 + j * 42; return `<text x="78" y="${y + 20}" text-anchor="end">${A[j][0]}</text><rect x="86" y="${y}" width="${(A[j][5] * p).toFixed(1)}" height="29" fill="none" stroke="var(--texte2)" stroke-dasharray="5 4"/><rect x="86" y="${y}" width="${(x * p).toFixed(1)}" height="29" fill="var(--domaine)" fill-opacity=".8"/><text x="${(94 + A[j][5] * p).toFixed(1)}" y="${y + 20}">${n(x)} (${n(100 * (x / A[j][5] - 1)).replace("-", "−")} %)</text>`; }).join("");
    document.getElementById("es-v").textContent = S;
    const t = S / 40;
    document.getElementById("es-lu").textContent = `Coût annuel : ${n(cout(q))} DA. ` + (b ? `Un mètre carré de plus vaut environ ${n(b)} DA par an. Tout réduire de ${n(100 * (1 - t), Number.isInteger(100 * (1 - t)) ? 0 : 1)} % coûterait ${n(48000 * (t + 1 / t))} DA.` : "Le dépôt est assez grand : un mètre carré de plus ne vaut rien.");
  };
  r.addEventListener("input", dessiner); new ResizeObserver(dessiner).observe(svg.parentNode);
}
