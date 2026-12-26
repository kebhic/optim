/* Essai des graphes, chapitre 1 : inspecter les dix routes en partant du réservoir, et y revenir. */
{
  const $ = i => document.getElementById(i), svg = $("es-svg"), L = { RA: 9, RB: 6, AC: 1, BC: 3, AD: 8, BE: 3, CD: 5, CE: 7, DH: 2, EH: 9 }, P = { R: [0, 1], A: [1, 0], B: [1, 2], C: [2, 1], D: [3, 0], E: [3, 2], H: [4, 1] };
  let t = "R"; const cle = (a, b) => a + b in L ? a + b : b + a in L ? b + a : "", fait = () => { const n = {}; for (let i = 1; i < t.length; i++) { const e = cle(t[i - 1], t[i]); n[e] = (n[e] || 0) + 1; } return n; };
  const dessiner = () => {
    const n = fait(), x = t.at(-1), W = svg.clientWidth, H = 250, r = W > 500 ? 19 : 15, X = a => r + 4 + (W - 2 * r - 8) * P[a][0] / 4, Y = a => 32 + 92 * P[a][1], km = [...t].slice(1).reduce((s, b, i) => s + L[cle(t[i], b)], 0), reste = Object.keys(L).filter(e => !n[e]);
    svg.setAttribute("height", H); svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    svg.innerHTML = Object.keys(L).map(e => { const k = n[e] || 0, a = [X(e[0]), Y(e[0])], b = [X(e[1]), Y(e[1])], m = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]; return `<path d="M${a}L${b}" stroke="var(--${k > 1 ? "erreur" : k ? "domaine" : "texte2"})" stroke-width="${k ? 3 + 2 * k : 2}"${k ? "" : ' stroke-dasharray="6 5"'}/><rect x="${m[0] - 13}" y="${m[1] - 11}" width="26" height="22" fill="var(--fond)"/><text x="${m[0]}" y="${m[1] + 5}" text-anchor="middle">${L[e]}</text>`; }).join("") + Object.keys(P).map(a => `<circle cx="${X(a)}" cy="${Y(a)}" r="${a == x ? r + 3 : r}" fill="var(--${a == x ? "texte" : "domaine"})"/><text x="${X(a)}" y="${Y(a) + 5}" text-anchor="middle" style="fill:var(--fond);font-weight:600">${a}</text>`).join("");
    const fini = !reste.length && x == "R";
    $("es-b").innerHTML = (fini ? "" : Object.keys(P).filter(a => cle(a, x)).map(a => `<button class="bt" type="button" data-a="${a}">Aller à ${a}</button>`).join("")) + (t.length > 1 ? `<button class="bt" type="button" data-a="-">Reculer</button><button class="bt" type="button" data-a="0">Recommencer</button>` : "");
    $("es-lu").textContent = t.length < 2 ? "Vous êtes au réservoir. Il reste 10 routes à voir." : `Trajet : ${[...t].join(", ")}. Vous avez fait ${km} km. ` + (fini ? (km == 62 ? "Bravo : personne ne peut faire mieux." : `Tout est vu. On peut le faire en 62 km : il y a ${km - 62} km de trop.`) : reste.length ? `Il reste ${reste.length} route${reste.length > 1 ? "s" : ""} à voir : ${reste.join(", ")}.` : "Tout est vu. Revenez au réservoir.");
  };
  $("es-b").addEventListener("click", ev => { const b = ev.target.closest("button"); if (!b) return; const a = b.dataset.a; t = a == "0" ? "R" : a == "-" ? t.slice(0, -1) : t + a; dessiner(); ($("es-b").querySelector(`[data-a="${a}"]`) || $("es-b").querySelector("button"))?.focus({ preventScroll: true }); });
  new ResizeObserver(dessiner).observe(svg.parentNode);
}
