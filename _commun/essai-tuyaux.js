/* Essai des graphes, chapitre 2 : choisir des routes, et relier les sept lieux avec le moins de kilomètres. */
{
  const $ = i => document.getElementById(i), svg = $("es-svg"), L = { RA: 9, RB: 6, AC: 1, BC: 3, AD: 8, BE: 3, CD: 5, CE: 7, DH: 2, EH: 9 }, P = { R: [0, 1], A: [1, 0], B: [1, 2], C: [2, 1], D: [3, 0], E: [3, 2], H: [4, 1] }, pris = new Set();
  /* Les lieux reliés à x, sans la route s */
  const relies = (x, s) => { const m = [x]; for (const a of m) for (const e of pris) if (e != s && e.includes(a)) { const b = e.replace(a, ""); if (!m.includes(b)) m.push(b); } return m; };
  $("es-b").innerHTML = Object.keys(L).map(e => `<button class="bt" type="button" aria-pressed="false" data-e="${e}">${e}, ${L[e]} km</button>`).join("") + `<button class="bt" type="button" data-e="0">Tout effacer</button>`;
  const dessiner = () => {
    const W = svg.clientWidth, H = 250, r = W > 500 ? 19 : 15, X = a => r + 4 + (W - 2 * r - 8) * P[a][0] / 4, Y = a => 32 + 92 * P[a][1], R = relies("R"), seuls = Object.keys(P).filter(a => !R.includes(a)), boucle = [...pris].filter(e => relies(e[0], e).includes(e[1])), km = [...pris].reduce((s, e) => s + L[e], 0);
    svg.setAttribute("height", H); svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    svg.innerHTML = Object.keys(L).map(e => { const k = pris.has(e), a = [X(e[0]), Y(e[0])], b = [X(e[1]), Y(e[1])], m = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]; return `<path d="M${a}L${b}" stroke="var(--${k ? boucle.includes(e) ? "erreur" : "domaine" : "texte2"})" stroke-width="${k ? 6 : 2}"${k ? "" : ' stroke-dasharray="6 5"'}/><rect x="${m[0] - 13}" y="${m[1] - 11}" width="26" height="22" fill="var(--fond)"/><text x="${m[0]}" y="${m[1] + 5}" text-anchor="middle">${L[e]}</text>`; }).join("") + Object.keys(P).map(a => `<circle cx="${X(a)}" cy="${Y(a)}" r="${r}" fill="var(--${R.includes(a) ? "domaine" : "texte2"})"/><text x="${X(a)}" y="${Y(a) + 5}" text-anchor="middle" style="fill:var(--fond);font-weight:600">${a}</text>`).join("");
    for (const b of $("es-b").querySelectorAll("[aria-pressed]")) { const k = pris.has(b.dataset.e); b.setAttribute("aria-pressed", k); b.classList.toggle("bt-1", k); }
    $("es-lu").textContent = !pris.size ? "Aucune route n’est choisie. Six lieux attendent l’eau du réservoir." : `${pris.size} route${pris.size > 1 ? "s" : ""}, ${km} km. ` + (seuls.length ? `Sans eau : ${seuls.join(", ")}. ` : "Tous les lieux ont de l’eau. ") + (boucle.length ? `Il y a un cycle : on peut enlever l’une de ces routes : ${boucle.join(", ")}.` : seuls.length ? "" : km == 20 ? "Bravo : personne ne peut faire moins." : `C’est un arbre, mais il y a ${km - 20} km de trop.`);
  };
  $("es-b").addEventListener("click", ev => { const b = ev.target.closest("button"); if (!b) return; const e = b.dataset.e; if (e == "0") pris.clear(); else if (!pris.delete(e)) pris.add(e); dessiner(); });
  new ResizeObserver(dessiner).observe(svg.parentNode);
}
