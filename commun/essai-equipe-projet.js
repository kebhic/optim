/* Essai de la gestion de projet, chapitre 7 : placer les tâches d'une liste avec un nombre limité de personnes. */
{
  const $ = i => document.getElementById(i), svg = $("es-svg"), T = [..."ABCDEFGHIJ"], D = [3, 4, 8, 2, 6, 5, 3, 2, 4, 1], R = [2, 1, 3, 1, 1, 2, 2, 3, 1, 1], V = ["", "A", "B", "A", "D", "B", "F", "CE", "B", "GH"], U = [0, 3, 7, 7, 9, 9, 14, 15, 14, 17], MIN = { 3: 26, 4: 26, 5: 20, 6: 18, 7: 18 }, K = "u c l".split(" ");
  const cle = { u: i => U[i], c: i => D[i], l: i => -D[i] }, placer = (k, r) => {
    const L = T.map((_, i) => i).sort((a, b) => cle[r](a) - cle[r](b) || a - b), s = {}, u = Array(80).fill(0);
    while (L.length) { const n = L.findIndex(i => [...V[i]].every(p => T.indexOf(p) in s)), i = L.splice(n, 1)[0]; let t = Math.max(0, ...[...V[i]].map(p => s[T.indexOf(p)] + D[T.indexOf(p)])); while (u.slice(t, t + D[i]).some(c => c + R[i] > k)) t++; s[i] = t; for (let j = t; j < t + D[i]; j++) u[j] += R[i]; }
    return [s, Math.max(...T.map((_, i) => s[i] + D[i]))];
  };
  const dessiner = () => {
    const k = +$("es-k").value, r = $("es-r").value, [s, F] = placer(k, r), W = svg.clientWidth, h = 24, b = 7 * h + 14, H = b + 48, X = v => 22 + (W - 32) * v / 30, w = X(1) - X(0); let o = "";
    for (let v = 0; v < F; v++) { let n = 0; for (const i of T.map((_, i) => i).filter(i => s[i] <= v && v < s[i] + D[i]).sort((a, c) => s[a] - s[c] || a - c)) for (let q = 0; q < R[i]; q++, n++) o += `<rect x="${(X(v) + .5).toFixed(1)}" y="${b - h * (n + 1) + 1}" width="${(w - 1).toFixed(1)}" height="${h - 2}" fill="var(--domaine)" fill-opacity=".45"/>` + (w > 15 || v == s[i] ? `<text x="${(X(v) + w / 2).toFixed(1)}" y="${b - h * n - 7}" text-anchor="middle" style="font-size:${w > 15 ? 13 : 11}px">${T[i]}</text>` : ""); }
    svg.setAttribute("height", H); svg.setAttribute("viewBox", `0 0 ${W} ${H}`); $("es-ko").textContent = k;
    svg.innerHTML = o + `<path d="M${X(0)} ${b}H${X(30).toFixed(1)}" stroke="var(--texte2)" stroke-width="1.5"/><path d="M${X(0)} ${b - h * k}H${X(30).toFixed(1)}" stroke="var(--erreur)" stroke-width="2" stroke-dasharray="7 5"/><path d="M${X(F).toFixed(1)} 6V${b}" stroke="var(--texte)" stroke-width="2.5"/>` + [0, 5, 10, 15, 20, 25, 30].map(v => `<text x="${X(v).toFixed(1)}" y="${b + 18}" text-anchor="middle">${v}</text>`).join("") + [1, 3, 5, 7].map(v => `<text x="12" y="${b - h * v + 5}" text-anchor="middle">${v}</text>`).join("") + `<text x="${W / 2}" y="${b + 40}" text-anchor="middle" style="fill:var(--texte2)">semaines</text>`;
    const e = F - MIN[k]; $("es-lu").textContent = `Avec ${k} personnes, cette règle donne ${F} semaines. ` + (e ? `Ce n’est pas le mieux : ${MIN[k]} semaines suffisent, avec une autre liste.` : "Personne ne peut faire mieux avec cette équipe.");
  };
  $("es-k").addEventListener("input", dessiner); $("es-r").addEventListener("change", dessiner); new ResizeObserver(dessiner).observe(svg.parentNode);
}
