/* Essai de l'optimisation non linéaire, chapitre 6 : le lasso par coordonnées, sur les ventes simulées d'un magasin de miel. */
{
  const $ = i => document.getElementById(i), N = ["prix", "publicité", "revenu", "touristes", "pluie", "matchs"];
  const G = [[1.0, 0.19, 0.04, -0.02, 0.03, -0.28], [0.19, 1.0, 0.02, 0.1, 0.02, -0.12], [0.04, 0.02, 1.0, 0.78, -0.19, 0.06], [-0.02, 0.1, 0.78, 1.0, -0.23, 0.04], [0.03, 0.02, -0.19, -0.23, 1.0, 0.07], [-0.28, -0.12, 0.06, 0.04, 0.07, 1.0]], C = [-8.0, 3.6, 4.7, 4.7, -0.3, 1.7];
  const nb = v => (Math.abs(v) < 0.005 ? 0 : v).toLocaleString("fr", { maximumFractionDigits: 2 }).replace("-", "−"), seuil = (z, s) => Math.max(z - s, 0) - Math.max(-z - s, 0);
  const lasso = s => {
    const b = N.map(() => 0); let tours = 0, ecart = 1;
    while (ecart > 1e-6 && tours < 2000) { ecart = 0; tours++; b.forEach((a, j) => { const z = C[j] - G[j].reduce((t, g, k) => t + g * b[k], 0) + a, n = seuil(z, s); ecart = Math.max(ecart, Math.abs(n - a)); b[j] = n; }); }
    return [b, tours];
  };
  $("es-l").innerHTML = `<label style="display:block;margin:.6rem 0">Pénalité : <strong></strong><input type="range" min="0" max="8.5" step="0.1" value="0" style="display:block;width:100%;max-width:26rem;accent-color:var(--domaine)"></label>`;
  const R = $("es-l").querySelector("input"), S = $("es-l").querySelector("strong"), X = v => 214 + 11 * v;
  const dessiner = () => {
    const [b, tours] = lasso(+R.value), garde = N.filter((_, j) => Math.abs(b[j]) > 1e-4), bon = garde.join() == N.slice(0, 3).join();
    S.textContent = nb(+R.value);
    $("es-t").innerHTML = `<svg viewBox="0 0 390 236" role="img" aria-label="Les six coefficients, en barres" style="width:100%;max-width:32rem;height:auto;font:13px 'IBM Plex Sans',Arial,sans-serif;fill:var(--texte)"><path d="M${X(0)} 4V226" stroke="var(--texte)" stroke-width="1.5"/>${b.map((v, j) => { const y = 10 + 36 * j, nul = Math.abs(v) < 1e-4; return `<text x="4" y="${y + 18}"${nul ? ' style="fill:var(--texte2)"' : ""}>${N[j]}</text>${nul ? "" : `<rect x="${Math.min(X(0), X(v)).toFixed(1)}" y="${y + 3}" width="${Math.abs(11 * v).toFixed(1)}" height="22" fill="var(--${j < 3 ? "domaine" : "texte2"})"/>`}<text x="${v >= 0 ? X(v) + 7 : X(0) + 7}" y="${y + 18}">${nb(v)}</text>`; }).join("")}</svg>`;
    $("es-lu").textContent = `${garde.length ? `${garde.length} variable${garde.length > 1 ? "s" : ""} gardée${garde.length > 1 ? "s" : ""}\u00a0: ${garde.join(", ")}` : "Aucune variable n’est gardée"}. ` + (bon ? "Ce sont exactement les trois variables utiles." : +R.value == 0 ? "Sans pénalité, c’est la régression ordinaire." : garde.length > 3 ? "Il reste des variables inutiles." : "La pénalité est trop forte\u00a0: une variable utile a disparu.") + ` Calcul en ${tours} tour${tours > 1 ? "s" : ""}.`;
  };
  R.addEventListener("input", dessiner);
  $("es-b").innerHTML = [["Aucune pénalité", 0], ["Pénalité 1", 1], ["Pénalité 2,5", 2.5], ["Pénalité 5", 5]].map(([n, v]) => `<button class="bt" type="button" data-b="${v}">${n}</button>`).join("");
  $("es-b").addEventListener("click", ev => { const b = ev.target.closest("button"); if (b) { R.value = b.dataset.b; dessiner(); } });
  dessiner();
}
