/* Essai de l'introduction, chapitre 6 : quatre semaines, un coût de lancement et un coût de stockage. */
{
  const $ = i => document.getElementById(i), svg = $("es-svg"), R = [...document.querySelectorAll("#essai input")], D = [10, 20, 15, 35], n = x => x.toLocaleString("fr");
  const dessiner = () => {
    const p = R.map(r => +r.value), W = svg.clientWidth, h = 200, w = W / 4, u = 1.65, yb = 176; let s = 0, S = [], k = -1;
    p.forEach((a, t) => { s += a - D[t]; S.push(s); if (s < 0 && k < 0) k = t; });
    R.forEach(r => r.previousElementSibling.textContent = r.value); svg.setAttribute("height", h); svg.setAttribute("viewBox", `0 0 ${W} ${h}`);
    const b = w * .34, H = v => Math.max(0, v) * u;
    svg.innerHTML = p.map((a, t) => { const x = t * w + w * .1; return `<rect x="${x.toFixed(1)}" y="${(yb - H(a)).toFixed(1)}" width="${b.toFixed(1)}" height="${H(a).toFixed(1)}" fill="var(--domaine)" fill-opacity=".7"/><rect x="${x.toFixed(1)}" y="${(yb - H(D[t])).toFixed(1)}" width="${b.toFixed(1)}" height="${H(D[t]).toFixed(1)}" fill="none" stroke="var(--texte)" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="${(x + b + 4).toFixed(1)}" y="${(yb - H(S[t])).toFixed(1)}" width="${(b * .8).toFixed(1)}" height="${H(S[t]).toFixed(1)}" fill="var(--texte2)" fill-opacity=".5"/><text x="${(t * w + w / 2).toFixed(1)}" y="195" text-anchor="middle">sem. ${t + 1}</text>`; }).join("") + `<line x1="0" y1="${yb}" x2="${W}" y2="${yb}" stroke="var(--texte)"/>`;
    const L = p.filter(a => a > 0).length, G = S.reduce((a, b) => a + b, 0), c = 500 * L + 10 * G;
    $("es-lu").textContent = k >= 0 ? `Il manque ${-S[k]} caisses la semaine ${k + 1}.` : `${L} lancements et ${n(10 * G)} DA de stockage : ${n(c)} DA. ` + (c == 1650 ? "C’est le coût minimal." : "On peut faire mieux.");
  };
  R.forEach(r => r.addEventListener("input", dessiner)); new ResizeObserver(dessiner).observe(svg.parentNode);
}
