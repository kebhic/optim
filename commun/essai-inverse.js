/* Essai de la programmation linéaire, chapitre 5 : choisir une base, voir l'inverse, le plan, les prix et les gains nets. */
{
  const $ = i => document.getElementById(i), svg = $("es-svg"), R = [...document.querySelectorAll("#essai input")], A = [[1, 2, 1, 1, 0, 0], [1, 3, 2, 0, 1, 0], [1, 3, 1, 0, 0, 1]], b = [40, 70, 80], c = [4, 9, 6, 0, 0, 0], N = ["x₁", "x₂", "x₃", "e₁", "e₂", "e₃"], Q = ["le jus", "le concentré", "la sauce", "l’écart des tomates", "l’écart de la cuisson", "l’écart de la mise en boîte"], n = v => (Math.round(v * 100) / 100 || 0).toLocaleString("fr").replace("-", "−");
  const inverser = L => {
    const T = A.map((a, i) => [...L.map(j => a[j]), ...[0, 1, 2].map(k => +(k == i))]);
    for (let k = 0; k < 3; k++) {
      let p = k; for (let i = k; i < 3; i++) if (Math.abs(T[i][k]) > Math.abs(T[p][k])) p = i;
      if (Math.abs(T[p][k]) < 1e-9) return null;
      [T[k], T[p]] = [T[p], T[k]]; const q = T[k][k]; T[k] = T[k].map(v => v / q); T.forEach((l, i) => { if (i != k) { const f = l[k]; T[i] = l.map((v, j) => v - f * T[k][j]); } });
    }
    return T.map(l => l.slice(3));
  };
  const dessiner = () => {
    const L = R.flatMap((r, j) => r.checked ? [j] : []), W = Math.min(svg.clientWidth, 460), h = 186, V = L.length == 3 ? inverser(L) : null; svg.setAttribute("height", h); svg.setAttribute("viewBox", `0 0 ${svg.clientWidth} ${h}`);
    if (!V) { svg.innerHTML = ""; $("es-lu").textContent = L.length < 3 ? `Choisissez encore ${3 - L.length} inconnue${L.length < 2 ? "s" : ""}.` : L.length > 3 ? "Une base a trois inconnues ici. Décochez-en une ou plusieurs." : "Ces trois colonnes sont liées : la matrice n’a pas d’inverse, et ce n’est pas une base."; return; }
    const x = V.map(l => l.reduce((t, v, j) => t + v * b[j], 0)), y = [0, 1, 2].map(j => V.reduce((t, l, i) => t + c[L[i]] * l[j], 0)), g = y.reduce((t, v, j) => t + v * b[j], 0), C = k => 48 + (W - 60) * (k + .5) / 4, t = (X, Y, s, e = "") => `<text x="${X}" y="${Y}" text-anchor="middle" ${e}>${s}</text>`, G = 'style="font-weight:600"';
    let s = `<rect x="48" y="28" width="${(W - 60) * .75}" height="108" fill="var(--domaine)" fill-opacity=".3"/>` + ["e₁", "e₂", "e₃", "plan"].map((q, k) => t(C(k), 18, q)).join("");
    V.forEach((l, i) => { s += t(22, 52 + 34 * i, N[L[i]], G) + l.map((v, k) => t(C(k), 52 + 34 * i, n(v))).join("") + t(C(3), 52 + 34 * i, n(x[i]), G); });
    s += `<path d="M8 142H${W - 12}" stroke="var(--texte2)"/>` + t(22, 166, "prix") + y.map((v, k) => t(C(k), 166, n(v), G)).join("") + t(C(3), 166, n(g), G); svg.innerHTML = s;
    const r = c.map((v, j) => v - y.reduce((z, q, i) => z + q * A[i][j], 0)), P = [0, 1, 2, 3, 4, 5].filter(j => !L.includes(j) && r[j] > 1e-9), M = L.filter((_, i) => x[i] < -1e-9), hors = [0, 1, 2, 3, 4, 5].filter(j => !L.includes(j));
    $("es-lu").textContent = "Gains nets : " + hors.map(j => `${n(r[j])} pour ${Q[j]}`).join(", ") + ". " + (M.length ? `Ce plan est impossible : ${M.map(j => N[j]).join(" et ")} ${M.length > 1 ? "sont négatives" : "est négative"}.` : `Le gain est de ${n(g)}. ` + (P.length ? "On peut faire mieux." : "Aucun gain net n’est positif : c’est un meilleur plan."));
  };
  R.forEach(r => r.addEventListener("input", dessiner)); new ResizeObserver(dessiner).observe(svg.parentNode);
}
