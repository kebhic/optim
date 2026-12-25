/* Essai de la programmation linéaire, chapitre 2 : choisir trois inconnues nulles, calculer le point. */
{
  const $ = i => document.getElementById(i), svg = $("es-svg"), R = [...document.querySelectorAll("#essai input")], A = [[1, 2, 1, 1, 0, 0], [1, 3, 2, 0, 1, 0], [1, 3, 1, 0, 0, 1]], B = [40, 70, 80], G = [4, 9, 6], N = ["x₁", "x₂", "x₃", "e₁", "e₂", "e₃"], n = v => v.toLocaleString("fr", { maximumFractionDigits: 1 }).replace("-", "−");
  const O = [0, 0, 0], J = [40, 0, 0], C = [0, 20, 0], S = [0, 0, 35], M = [10, 0, 30], K = [0, 10, 20];
  const resoudre = L => {
    const T = A.map((a, i) => [...L.map(j => a[j]), B[i]]);
    for (let k = 0; k < 3; k++) {
      let p = k; while (p < 3 && Math.abs(T[p][k]) < 1e-9) p++; if (p == 3) return null;
      [T[k], T[p]] = [T[p], T[k]]; const q = T[k][k]; T[k] = T[k].map(v => v / q);
      T.forEach((t, i) => { if (i != k) { const f = t[k]; T[i] = t.map((v, c) => v - f * T[k][c]); } });
    }
    const x = Array(6).fill(0); L.forEach((j, i) => x[j] = Math.abs(T[i][3]) < 1e-9 ? 0 : T[i][3]); return x;
  };
  const dessiner = () => {
    const W = svg.clientWidth, f = Math.min(W / 520, .85), h = 330 * f, P = p => [W / 2 - 30 * f - 4.3 * f * p[0] + 12.2 * f * p[1], 226 * f + 2.5 * f * p[0] + 2 * f * p[1] - 6.1 * f * p[2]], pt = L => L.map(p => P(p).map(v => v.toFixed(1)).join()).join(" ");
    const nul = R.flatMap((r, j) => r.checked ? [j] : []), base = [0, 1, 2, 3, 4, 5].filter(j => !nul.includes(j)), x = nul.length == 3 ? resoudre(base) : null;
    svg.setAttribute("height", h); svg.setAttribute("viewBox", `0 0 ${W} ${h}`);
    let s = `<polygon points="${pt([J, C, K, M])}" fill="var(--domaine)" fill-opacity=".3" stroke="var(--domaine)" stroke-width="2"/><polygon points="${pt([S, M, K])}" fill="var(--domaine)" fill-opacity=".55" stroke="var(--domaine)" stroke-width="2"/>` + [J, C, S].map(q => `<polyline points="${pt([O, q])}" stroke="var(--texte2)" stroke-dasharray="5 5" fill="none"/>`).join(""), m;
    if (nul.length != 3) m = nul.length < 3 ? `Choisissez encore ${3 - nul.length} inconnue${nul.length < 2 ? "s" : ""} nulle${nul.length < 2 ? "s" : ""}.` : "Il faut trois inconnues nulles seulement. Décochez-en une ou plusieurs.";
    else if (!x) m = "Ces trois faces ne se croisent pas en un seul point : les colonnes sont liées.";
    else {
      const g = G.reduce((t, q, j) => t + q * x[j], 0), neg = N.filter((_, j) => x[j] < 0), q = P(x), dans = q[0] > 8 && q[0] < W - 8 && q[1] > 8 && q[1] < h - 8;
      if (dans) s += `<circle cx="${q[0].toFixed(1)}" cy="${q[1].toFixed(1)}" r="8" fill="var(${neg.length ? "--erreur" : g == 220 ? "--optimum" : "--texte"})" stroke="var(--texte)" stroke-width="1.5"/>`;
      m = `Le point est (${x.slice(0, 3).map(n).join(" ; ")}). ` + (neg.length ? `Il est hors du solide, car ${neg.map(k => `${k} = ${n(x[N.indexOf(k)])}`).join(" et ")}.` : g == 220 ? "C’est le meilleur sommet : gain 220." : `C’est un sommet, avec un gain de ${n(g)}.`);
    }
    svg.innerHTML = s; $("es-lu").textContent = m;
  };
  R.forEach(r => r.addEventListener("input", dessiner)); new ResizeObserver(dessiner).observe(svg.parentNode);
}
