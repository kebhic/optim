/* Essai des nombres entiers, chapitre 5 : séparation et coupes, étape par étape. Les relaxations sont résolues par un petit simplexe dual. */
{
  /* min c z, avec A z <= b, z >= 0 et c >= 0 */
  const dual = (c, A, b) => {
    const m = A.length, n = c.length, T = A.map((a, i) => [...a, ...A.map((_, k) => +(k == i)), b[i]]), Z = [...c, ...A.map(() => 0), 0], B = A.map((_, i) => n + i), E = 1e-9;
    for (let k = 0; k < 2000; k++) {
      let r = -1; T.forEach((t, i) => { if (t[n + m] < -E && (r < 0 || t[n + m] < T[r][n + m] - E)) r = i; });
      if (r < 0) { const z = Array(n).fill(0); B.forEach((v, i) => { if (v < n) z[v] = T[i][n + m]; }); return { L: -Z[n + m], z }; }
      let e = -1, q = Infinity; for (let j = 0; j < n + m; j++) if (T[r][j] < -E) { const x = Z[j] / -T[r][j]; if (x < q - 1e-12) { q = x; e = j; } }
      if (e < 0) return null;
      const p = T[r][e]; T[r] = T[r].map(v => v / p); [...T, Z].forEach(t => { if (t != T[r] && t[e]) { const f = t[e]; T[r].forEach((v, j) => t[j] -= f * v); } }); B[r] = e;
    }
    return null;
  };
  const F = [10, 8, 9, 12], C = [[3, 9, 5, 2, 2, 8], [4, 10, 8, 8, 8, 10], [2, 10, 6, 12, 3, 4], [8, 6, 2, 2, 11, 1]], TRI = [[0, 0], [2, 0], [0, 3], [3, 3], [2, 5], [3, 5]];
  // cas e : chaîne de ?, 1, 0 ; liens : tableau de [i, j] ; tri : coupe du triangle ajoutée ?
  const resoudre = (e, liens, tri) => {
    if (e == "0000") return null;
    const X = (i, j) => 4 + 6 * i + j, A = [], b = [], v = (o, r) => { const a = Array(28).fill(0); for (const [k, q] of o) a[k] = q; A.push(a); b.push(r); };
    C[0].forEach((_, j) => v(C.map((_, i) => [X(i, j), -1]), -1));
    C.forEach((l, i) => { if (e[i] == "1") v([[i, -1]], -1); v([[i, 1]], e[i] == "0" ? 0 : 1); v([[i, -6], ...l.map((_, j) => [X(i, j), 1])], 0); });
    liens.forEach(([i, j]) => v([[i, -1], [X(i, j), 1]], 0));
    if (tri) v([[0, -1], [2, -1], [3, -1], ...TRI.map(([i, j]) => [X(i, j), 1])], 1);
    const r = dual([...F, ...C.flat()], A, b); return r && { L: r.L, y: r.z.slice(0, 4), x: C.map((l, i) => l.map((_, j) => r.z[X(i, j)])) };
  };
  const $ = i => document.getElementById(i), n = v => v.toLocaleString("fr", { maximumFractionDigits: 2 }), EPS = 1e-6;
  const nom = e => [...e].map((c, i) => c == "?" ? "" : `D${i + 1} ${c == "1" ? "ouvert" : "fermé"}`).filter(Boolean).join(", ") || "tout est libre";
  let U, P, J, liens, tri, calculs, cas;
  const calculer = () => {
    const r = resoudre(cas.e, liens, tri); calculs++; cas.r = r; if (!r) { cas.fin = "impossible"; return; }
    cas.H.push(r.L); cas.V = []; r.x.forEach((l, i) => l.forEach((v, j) => { if (v > r.y[i] + EPS) cas.V.push([i, j]); }));
    cas.fr = r.y.map((v, i) => i).filter(i => r.y[i] > EPS && r.y[i] < 1 - EPS);
    cas.T = !tri && !cas.V.length && TRI.reduce((s, [i, j]) => s + r.x[i][j], 0) > r.y[0] + r.y[2] + r.y[3] + 1 + EPS;
    if (Math.ceil(r.L - EPS) >= U) cas.fin = "trop cher"; else if (!cas.fr.length) { U = Math.round(r.L); cas.fin = `plan entier, U = ${U}`; }
  };
  const suite = () => { while (P.length && (!cas || cas.fin)) { cas = { e: P.pop(), H: [], fin: "" }; J.push(cas); calculer(); } montrer(); };
  const montrer = () => {
    const ouvert = !cas.fin;
    $("es-t").innerHTML = `<ol style="margin:.4rem 0;padding-left:1.8rem">${J.map(c => `<li>${nom(c.e)} : ${c.H.map(n).join(" → ")}${c.fin ? `, ${c.fin}` : ""}</li>`).join("")}</ol>`;
    $("es-lu").textContent = `Cas : ${J.length}. Calculs : ${calculs}. Meilleur plan connu : ${U}. ` + (ouvert ? `Parts ouvertes : ${cas.r.y.map((v, i) => `D${i + 1} ${n(Math.abs(v))}`).join(" ; ")}.` : "C’est fini : le minimum est 37. " + (calculs > 5 ? "On peut le faire en 5 calculs." : "Bravo : on ne peut pas faire moins ici."));
    $("es-b").innerHTML = (ouvert ? (cas.V.length ? `<button class="bt" type="button" data-a="v">Ajouter ${cas.V.length} lien${cas.V.length > 1 ? "s" : ""} violé${cas.V.length > 1 ? "s" : ""}</button>` : "") + (cas.T ? `<button class="bt" type="button" data-a="t">Ajouter la coupe du triangle</button>` : "") + cas.fr.map(i => `<button class="bt" type="button" data-a="${i}">Couper sur D${i + 1}</button>`).join("") : "") + `<button class="bt" type="button" data-a="r">Recommencer</button>`;
  };
  const debut = () => { U = 39; P = ["????"]; J = []; liens = []; tri = false; calculs = 0; cas = null; suite(); };
  $("es-b").addEventListener("click", ev => {
    const b = ev.target.closest("button"); if (!b) return; const a = b.dataset.a;
    if (a == "r") debut();
    else if (a == "v") { liens.push(...cas.V); calculer(); suite(); }
    else if (a == "t") { tri = true; calculer(); suite(); }
    else { cas.fin = `couper sur D${+a + 1}`; for (const v of ["0", "1"]) P.push(cas.e.slice(0, +a) + v + cas.e.slice(+a + 1)); suite(); }
    $("es-b").querySelector("button").focus();
  });
  debut();
}
