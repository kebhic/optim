/* Essai du chapitre 3 : le coût total selon la taille de la commande, pour deux règles de remise. */
{
  const svg = document.getElementById("es-svg"), r = document.getElementById("es-q"), o = document.getElementById("es-o");
  const D = 1200, K = 5000, S = [0, 300, 600], C = [1500, 1440, 1425], n = v => Math.round(v).toLocaleString("fr"); let tr = false;
  const achat = q => tr ? S.reduce((a, s, j) => a + C[j] * Math.max(0, Math.min(q, S[j + 1] ?? Infinity) - s), 0) : q * C[S.filter(s => q >= s).length - 1];
  const F = q => D / q * (K + achat(q)) + (.12 * achat(q) + 120 * q) / 2;
  const dessiner = () => {
    const q = +r.value, W = svg.clientWidth, h = 270, bas = tr ? 1.845e6 : 1.78e6, haut = tr ? 1.89e6 : 1.9e6, m = tr ? 434 : 300;
    const X = v => 14 + (v - 100) / 700 * (W - 34), Y = v => 215 - (v - bas) / (haut - bas) * 185;
    const seg = [0, 1, 2].map(j => { const p = []; for (let v = Math.max(100, S[j]); v <= (S[j + 1] ?? 800) - (tr || j === 2 ? 0 : .01); v += 5) p.push([v, F(v)]); if (S[j + 1]) p.push([S[j + 1] - .01, F(S[j + 1] - .01)]); return `<polyline points="${p.map(a => X(a[0]).toFixed(1) + "," + Y(a[1]).toFixed(1)).join(" ")}" fill="none" stroke="var(--domaine)" stroke-width="3"/>`; }).join("");
    svg.setAttribute("height", h); svg.setAttribute("viewBox", `0 0 ${W} ${h}`);
    svg.innerHTML = seg + `<line x1="${X(100)}" x2="${X(800)}" y1="225" y2="225" class="z-axe"/>` + [100, 300, 600, 800].map(v => `<text x="${X(v)}" y="245" text-anchor="${v === 100 ? "start" : v === 800 ? "end" : "middle"}">${v}</text>`).join("") + `<text x="${X(800)}" y="265" text-anchor="end">sacs par commande</text>`
      + `<line x1="${X(q)}" x2="${X(q)}" y1="${Y(F(q))}" y2="225" class="z-obj"/><circle cx="${X(q)}" cy="${Y(F(q))}" r="7" fill="var(--${Math.abs(q - m) < 5 ? "optimum" : "texte"})" stroke="var(--suropt)" stroke-width="1.5"/>`;
    document.getElementById("es-v").textContent = q;
    document.getElementById("es-lu").textContent = `Remise ${tr ? "par tranches" : "sur toute la commande"}. Prix moyen : ${n(achat(q) / q)} DA. Coût total : ${n(F(q))} DA par an, ` + (q === m ? "le plus bas possible." : Math.abs(q - m) < 5 ? `presque le minimum, atteint pour ${m} sacs.` : `soit ${n(F(q) - F(m))} DA de plus que le minimum.`);
    o.textContent = tr ? "Passer à la remise sur toute la commande" : "Passer à la remise par tranches";
  };
  o.addEventListener("click", () => { tr = !tr; dessiner(); }); r.addEventListener("input", dessiner); new ResizeObserver(dessiner).observe(svg.parentNode);
}
