/* Essai de la programmation linéaire, chapitre 3 : choisir l'inconnue qui entre, suivre le chemin sur le solide. */
{
  const $ = i => document.getElementById(i), svg = $("es-svg"), bar = $("es-b"), lu = $("es-lu"), N = ["x₁", "x₂", "x₃", "e₁", "e₂", "e₃"], Q = ["le jus", "le concentré", "la sauce", "les tomates en stock", "la cuisson libre", "la mise en boîte libre"], n = v => (Math.round(v * 100) / 100 || 0).toLocaleString("fr").replace("-", "−");
  const O = [0, 0, 0], J = [40, 0, 0], C = [0, 20, 0], S = [0, 0, 35], M = [10, 0, 30], K = [0, 10, 20]; let T, base, route, dit;
  const debut = () => { T = [[1, 2, 1, 1, 0, 0, 40], [1, 3, 2, 0, 1, 0, 70], [1, 3, 1, 0, 0, 1, 80], [4, 9, 6, 0, 0, 0, 0]]; base = [3, 4, 5]; route = [O]; dit = "Départ : on ne fabrique rien. "; };
  const plan = () => { const x = [0, 0, 0]; base.forEach((j, i) => { if (j < 3) x[j] = T[i][6]; }); return x; };
  const pas = k => {
    const q = [0, 1, 2].map(i => T[i][k] > 1e-9 ? T[i][6] / T[i][k] : Infinity), s = q.indexOf(Math.min(...q)), p = T[s][k]; dit = `Entre ${N[k]}, sort ${N[base[s]]}. `;
    T[s] = T[s].map(v => v / p); T.forEach((t, i) => { if (i != s) { const f = t[k]; T[i] = t.map((v, c) => v - f * T[s][c]); } }); base[s] = k; route.push(plan()); montrer();
  };
  const montrer = () => {
    bar.replaceChildren(); let reste = 0;
    [0, 1, 2, 3, 4, 5].filter(j => !base.includes(j)).forEach(j => { const r = T[3][j]; if (r > 1e-9) { reste++; const b = document.createElement("button"); b.type = "button"; b.className = "bt"; b.textContent = `Faire entrer ${Q[j]} (+${n(r)})`; b.onclick = () => pas(j); bar.append(b); } });
    if (route.length > 1) { const b = document.createElement("button"); b.type = "button"; b.className = "bt"; b.textContent = "Recommencer"; b.onclick = () => { debut(); montrer(); }; bar.append(b); }
    const x = plan(), g = -T[3][6], k = route.length - 1; lu.textContent = dit + `Plan : ${n(x[0])} de jus, ${n(x[1])} de concentré, ${n(x[2])} de sauce. Gain : ${n(g)}. ` + (reste ? "On peut encore monter." : `Aucun gain net n’est positif : c’est le meilleur plan, en ${k} pas.`); dessiner();
  };
  const dessiner = () => {
    const W = svg.clientWidth, f = Math.min(W / 520, .85), h = 330 * f, P = p => [W / 2 - 30 * f - 4.3 * f * p[0] + 12.2 * f * p[1], 226 * f + 2.5 * f * p[0] + 2 * f * p[1] - 6.1 * f * p[2]], pt = L => L.map(p => P(p).map(v => v.toFixed(1)).join()).join(" "), d = P(route[route.length - 1]), fini = Math.abs(T[3][6] + 220) < 1e-6;
    svg.setAttribute("height", h); svg.setAttribute("viewBox", `0 0 ${W} ${h}`);
    svg.innerHTML = `<polygon points="${pt([J, C, K, M])}" fill="var(--domaine)" fill-opacity=".3" stroke="var(--domaine)" stroke-width="2"/><polygon points="${pt([S, M, K])}" fill="var(--domaine)" fill-opacity=".55" stroke="var(--domaine)" stroke-width="2"/>` + [J, C, S].map(q => `<polyline points="${pt([O, q])}" stroke="var(--texte2)" stroke-dasharray="5 5" fill="none"/>`).join("") + `<polyline points="${pt(route)}" fill="none" stroke="var(--texte)" stroke-width="4" stroke-linejoin="round"/>` + route.map(q => `<circle cx="${P(q)[0].toFixed(1)}" cy="${P(q)[1].toFixed(1)}" r="5" fill="var(--texte)"/>`).join("") + `<circle cx="${d[0].toFixed(1)}" cy="${d[1].toFixed(1)}" r="9" fill="var(${fini ? "--optimum" : "--texte"})" stroke="var(--texte)" stroke-width="1.5"/>`;
  };
  debut(); montrer(); new ResizeObserver(dessiner).observe(svg.parentNode);
}
