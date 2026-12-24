/* Essai du chapitre 1 : le stock en fin de mois selon le stock de départ et l'ordre des ventes. */
{
  const b = document.getElementById("essai"), svg = document.getElementById("es-svg"), r = document.getElementById("es-q"), o = document.getElementById("es-o");
  const V = { A: [100, 150, 200, 300, 250, 200], B: [300, 250, 200, 200, 150, 100] }, P = 200; let an = "B";
  const dessiner = () => {
    const s0 = +r.value, W = svg.clientWidth, h = 285, S = [s0]; V[an].forEach(v => S.push(S.at(-1) + P - v));
    const besoin = Math.max(...S.map(s => s0 - s)), X = m => 48 + m / 6 * (W - 72), Y = q => 170 - q * .33;
    svg.setAttribute("height", h); svg.setAttribute("viewBox", `0 0 ${W} ${h}`);
    const L = S.map((s, m) => X(m).toFixed(1) + "," + Y(s).toFixed(1)).join(" "), bas = Y(-230) + 22;
    svg.innerHTML = `<polyline points="${L}" fill="none" stroke="var(--domaine)" stroke-width="2.5"/><line x1="${X(0)}" x2="${X(0)}" y1="16" y2="${Y(-230)}" class="z-axe"/><line x1="${X(0)}" x2="${X(6)}" y1="${Y(0)}" y2="${Y(0)}" class="z-axe"/><text x="40" y="${Y(0) + 5}" text-anchor="end">0</text>`
      + S.map((s, m) => `<circle cx="${X(m)}" cy="${Y(s)}" r="5" fill="var(--${s < 0 ? "erreur" : "domaine"})"/><text x="${X(m) + (m ? 0 : 6)}" y="${Y(s) + (s < 0 ? 22 : -10)}" text-anchor="${m ? "middle" : "start"}">${String(s).replace("-", "−")}</text><text x="${X(m)}" y="${bas}" text-anchor="middle">${m}</text>`).join("");
    document.getElementById("es-v").textContent = s0;
    const n = S.filter(s => s < 0).length;
    document.getElementById("es-lu").textContent = `Année ${an}. ` + (n ? `Rupture dans ${n} mois sur 6.` : s0 === besoin ? "C’est le plus petit stock de départ sans rupture." : `Aucune rupture, mais ${s0 - besoin} palettes de trop.`);
    o.textContent = `Passer à l’année ${an === "A" ? "B" : "A"}`;
  };
  o.addEventListener("click", () => { an = an === "A" ? "B" : "A"; dessiner(); });
  r.addEventListener("input", dessiner); new ResizeObserver(dessiner).observe(b);
}
