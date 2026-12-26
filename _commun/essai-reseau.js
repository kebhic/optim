/* Essai de la gestion de projet, chapitre 1 : ajouter un lien au réseau de la crèche, et voir s'il reste un ordre possible. */
{
  const $ = i => document.getElementById(i), svg = $("es-svg"), T = [..."ABCDEFGHIJ"], V = { A: "", B: "A", C: "B", D: "A", E: "D", F: "B", G: "F", H: "CE", I: "B", J: "GH" }, Y = { A: 2, B: 1, C: 2, D: 3, E: 3, F: 1, G: 1, H: 2.5, I: 0, J: 2 };
  const niveaux = v => { const n = {}; for (let ok = 1; ok;) { ok = 0; for (const t of T) if (!n[t] && [...v[t]].every(p => n[p])) { n[t] = 1 + Math.max(0, ...[...v[t]].map(p => n[p])); ok = 1; } } return n; };
  const ordre = v => { const o = []; for (let t; t = T.find(x => !o.includes(x) && [...v[x]].every(p => o.includes(p)));) o.push(t); return o; };
  const mene = (a, b) => V[b].includes(a) || [...V[b]].some(p => mene(a, p));
  const dessiner = () => {
    const a = $("es-a").value, b = $("es-b").value, deja = V[b].includes(a), v = { ...V, [b]: V[b] + (a == b || deja ? "" : a) }, o = ordre(v), bloc = o.length < T.length, n = niveaux(bloc ? V : v), m = Math.max(...Object.values(n)), W = svg.clientWidth, H = 250, r = Math.min(17, W / m / 2.9), X = t => r + 4 + (W - 2 * r - 8) * (n[t] - 1) / (m - 1), Z = t => 34 + 62 * Y[t];
    const C = bloc ? T.filter(t => (t == a || mene(t, a)) && (t == b || mene(b, t))) : [];
    const fl = (p, q, k) => { const x = X(p), y = Z(p), u = X(q), w = Z(q), c = k ? "erreur" : "texte2", tour = u <= x, cx = (x + u) / 2, cy = tour ? Math.max(-40, Math.min(y, w) - 110) : (y + w) / 2, A = Math.atan2(w - cy, u - cx), S = Math.atan2(cy - y, cx - x), e = [u - r * Math.cos(A), w - r * Math.sin(A)], g = d => `${(e[0] - 9 * Math.cos(A + d)).toFixed(1)},${(e[1] - 9 * Math.sin(A + d)).toFixed(1)}`; return `<path d="M${(x + r * Math.cos(S)).toFixed(1)} ${(y + r * Math.sin(S)).toFixed(1)}Q${cx} ${cy} ${(e[0] - 7 * Math.cos(A)).toFixed(1)} ${(e[1] - 7 * Math.sin(A)).toFixed(1)}" fill="none" stroke="var(--${c})" stroke-width="${k ? 3 : 1.8}"/><polygon points="${e.map(z => z.toFixed(1))} ${g(.5)} ${g(-.5)}" fill="var(--${c})"/>`; };
    svg.setAttribute("height", H); svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    svg.innerHTML = T.map(q => [...v[q]].map(p => fl(p, q, C.includes(p) && C.includes(q) || !deja && p == a && q == b)).join("")).join("") + T.map(t => `<circle cx="${X(t)}" cy="${Z(t)}" r="${r}" fill="var(--${C.includes(t) ? "erreur" : "domaine"})"/><text x="${X(t)}" y="${Z(t) + 5}" text-anchor="middle" style="fill:var(--fond);font-weight:600">${t}</text>`).join("");
    $("es-lu").textContent = a == b ? "Une tâche ne peut pas s’attendre elle-même. Choisissez deux tâches différentes." : bloc ? `Impossible. Ces tâches s’attendent les unes les autres : ${C.join(", ")}. Il y a un cercle.` : deja ? "Ce lien existe déjà." : mene(a, b) ? `Possible, mais le lien est inutile : ${b} attend déjà ${a}, par un autre chemin.` : `Possible. Un ordre : ${o.join(", ")}. Le réseau a ${m} niveaux.`;
  };
  for (const i of ["es-a", "es-b"]) $(i).addEventListener("change", dessiner); new ResizeObserver(dessiner).observe(svg.parentNode);
}
