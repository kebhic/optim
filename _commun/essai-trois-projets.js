/* Essai de la gestion de projet, chapitre 8 : trois projets, une équipe de 5 personnes. */
{
  const $ = i => document.getElementById(i), svg = $("es-svg"), T = [..."ABCDEFGHIJUVWXPQR"], D = [3, 4, 8, 2, 6, 5, 3, 2, 4, 1, 2, 3, 2, 1, 3, 5, 2], R = [2, 1, 3, 1, 1, 2, 2, 3, 1, 1, 2, 3, 2, 1, 3, 4, 2], V = ["", "A", "B", "A", "D", "B", "F", "CE", "B", "GH", "", "U", "U", "VW", "", "P", "Q"];
  const L = { C: "ABCDEFGIHJ", E: "UVWX", S: "PQR" }, NOM = { C: "crèche", E: "école", S: "salle" }, FILL = { E: ["domaine", 1, "fond"], C: ["domaine", .38, "texte"], S: ["texte2", .38, "texte"] }, ORD = ["ECS", "ESC", "CES", "CSE", "SEC", "SCE"], n = x => T.indexOf(x), qui = i => Object.keys(L).find(p => L[p].includes(T[i]));
  const placer = (l, u = Array(120).fill(0), s = {}, bas = 0) => { for (const x of l) { const i = n(x); let t = Math.max(bas, ...[...V[i]].map(p => s[n(p)] + D[n(p)])); while (u.slice(t, t + D[i]).some(c => c + R[i] > 5)) t++; s[i] = t; for (let j = t; j < t + D[i]; j++) u[j] += R[i]; } return s; };
  const fins = s => Object.fromEntries(Object.keys(L).map(p => [p, Math.max(...[...L[p]].map(x => s[n(x)] + D[n(x)]))]));
  const plan = (o, suite) => { if (!suite) return placer([...o].map(p => L[p]).join("")); const s = {}, u = Array(120).fill(0); let b = 0; for (const p of o) { placer(L[p], u, s, b); b = Math.max(...[...L[p]].map(x => s[n(x)] + D[n(x)])); } return s; };
  const cout = (f, h) => 20 * f.E + 48 * f.C + h * f.S, ecrit = v => v.toLocaleString("fr-FR");
  const dessiner = () => {
    const h = +$("es-h").value, o = $("es-o").value, m = $("es-m").value === "1", s = plan(o, m), f = fins(s), W = svg.clientWidth, e = 26, b = 5 * e + 34, H = b + 48, X = v => 20 + (W - 32) * v / 36, w = X(1) - X(0); let g = "";
    for (let v = 0; v < 36; v++) { let k = 0; for (const i of T.map((_, i) => i).filter(i => s[i] <= v && v < s[i] + D[i]).sort((a, c) => "ECS".indexOf(qui(a)) - "ECS".indexOf(qui(c)) || s[a] - s[c] || a - c)) { const [c, a, q] = FILL[qui(i)]; for (let r = 0; r < R[i]; r++, k++) g += `<rect x="${(X(v) + .5).toFixed(1)}" y="${b - e * (k + 1) + 1}" width="${(w - 1).toFixed(1)}" height="${e - 2}" fill="var(--${c})" fill-opacity="${a}"/>` + (w > 14 ? `<text x="${(X(v) + w / 2).toFixed(1)}" y="${b - e * k - 8}" text-anchor="middle" style="font-size:12px;fill:var(--${q})">${T[i]}</text>` : ""); } }
    for (const p of "ECS") g += `<path d="M${X(f[p]).toFixed(1)} 24V${b}" stroke="var(--texte)" stroke-width="2.5"/><text x="${Math.min(X(f[p]), W - 22).toFixed(1)}" y="16" text-anchor="middle">${W > 560 ? NOM[p] : { E: "É", C: "C", S: "S" }[p]}</text>`;
    svg.setAttribute("height", H); svg.setAttribute("viewBox", `0 0 ${W} ${H}`); $("es-ho").textContent = h;
    svg.innerHTML = g + `<path d="M${X(0)} ${b}H${X(36).toFixed(1)}" stroke="var(--texte2)" stroke-width="1.5"/><path d="M${X(0)} ${b - e * 5}H${X(36).toFixed(1)}" stroke="var(--texte2)" stroke-width="2" stroke-dasharray="7 5"/>` + [0, 6, 12, 18, 24, 30, 36].map(v => `<text x="${X(v).toFixed(1)}" y="${b + 18}" text-anchor="middle">${v}</text>`).join("") + `<text x="${W / 2}" y="${b + 40}" text-anchor="middle" style="fill:var(--texte2)">semaines</text>`;
    const c = cout(f, h), C = ORD.map(q => cout(fins(plan(q, m)), h)), min = Math.min(...C);
    $("es-lu").textContent = `L’école finit à ${f.E}, la crèche à ${f.C} et la salle à ${f.S}. Le coût est ${ecrit(c)} milliers de dinars. ` + (c === min ? "C’est le meilleur des six ordres, avec cette façon de travailler." : `L’ordre ${[...ORD[C.indexOf(min)]].map(p => NOM[p]).join(", ")} coûte seulement ${ecrit(min)}.`);
  };
  for (const i of ["es-o", "es-m"]) $(i).addEventListener("change", dessiner);
  $("es-h").addEventListener("input", dessiner); new ResizeObserver(dessiner).observe(svg.parentNode);
}
