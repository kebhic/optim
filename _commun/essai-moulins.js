/* Essai de l'introduction, chapitre 8 : ouvrir des moulins, puis transporter au moindre coût. */
{
  const $ = i => document.getElementById(i), svg = $("es-svg"), r = $("es-q"), B = ["es-a", "es-b", "es-c"].map($), n = x => Math.round(x).toLocaleString("fr"), C = [[1, 6, 5, 9], [5, 2, 3, 2], [7, 2, 2, 4], [15, 15, 15, 15]], F = [200, 400, 250], K = [100, 100, 120], Q = [30, 20, 30, 40];
  /* Transport de coût minimal : on améliore tant qu'il existe un chemin d'un village vers une place libre (le « moulin » 3 reçoit les pertes). */
  const transport = (z, q) => {
    const k = K.map((v, i) => z[i] ? v : 0).concat(1e6), x = C.map(l => l.map(() => 0)), u = k.map(() => 0);
    q.forEach((reste, j0) => {
      while (reste > 1e-9) {
        const dm = C.map((l, i) => l[j0]), pm = C.map(() => [j0, -1]);
        for (let t = 0; t < 8; t++) C.forEach((_, i) => { if (dm[i] < 1e8) Q.forEach((_, j) => { if (x[i][j] > 1e-9) C.forEach((_, h) => { const d = dm[i] - C[i][j] + C[h][j]; if (d < dm[h] - 1e-9) { dm[h] = d; pm[h] = [j, i]; } }); }); });
        let b = -1; k.forEach((v, i) => { if (v - u[i] > 1e-9 && (b < 0 || dm[i] < dm[b])) b = i; });
        let f = Math.min(reste, k[b] - u[b]); for (let i = b; pm[i][1] >= 0; i = pm[i][1]) f = Math.min(f, x[pm[i][1]][pm[i][0]]);
        u[b] += f; for (let i = b; i >= 0;) { const [j, h] = pm[i]; x[i][j] += f; if (h >= 0) x[h][j] -= f; i = h; } reste -= f;
      }
    });
    const c = (a, b) => x.slice(a, b).reduce((s, l, i) => s + l.reduce((t, v, j) => t + v * C[a + i][j], 0), 0); return [c(0, 3), c(3, 4), x[3].reduce((a, b) => a + b, 0)];
  };
  const cout = (z, s) => { const [t, p, k] = transport(z, Q.map(v => v * s)), f = F.reduce((a, v, i) => a + (z[i] ? v : 0), 0); return [f, t, p, k, f + t + p]; };
  const dessiner = () => {
    const s = +r.value / 120, z = B.map(b => b.checked), c = cout(z, s), tous = [...Array(8).keys()].map(k => [1, 2, 4].map(b => !!(k & b))), m = tous.reduce((a, b) => cout(b, s)[4] < cout(a, s)[4] - 1e-6 ? b : a), W = svg.clientWidth, h = 74, p = (W - 4) / 2300; let x = 2;
    svg.setAttribute("height", h); svg.setAttribute("viewBox", `0 0 ${W} ${h}`);
    svg.innerHTML = [["--texte2", .5], ["--domaine", .65], ["--erreur", .7]].map(([k, o], i) => { const a = x; x += c[i] * p; return `<rect x="${a.toFixed(1)}" y="6" width="${(c[i] * p).toFixed(1)}" height="36" fill="var(${k})" fill-opacity="${o}"/>`; }).join("") + `<text x="2" y="64">ouverture ${n(c[0])}, transport ${n(c[1])}, pertes ${n(c[2])}</text>`;
    const nom = z => { const l = ["A", "B", "C"].filter((_, i) => z[i]); return l.length ? l.join(" et ") : "aucun"; };
    $("es-v").textContent = r.value; $("es-lu").textContent = `Coût : ${n(c[4])} milliers de dinars, ${n(c[3])} tonne${c[3] > 1.5 ? "s" : ""} perdue${c[3] > 1.5 ? "s" : ""}. ` + (c[4] - cout(m, s)[4] < 1e-6 ? "C’est le meilleur choix pour cette récolte." : `Le meilleur choix pour cette récolte est ${nom(m)}, à ${n(cout(m, s)[4])}.`);
  };
  [r, ...B].forEach(e => e.addEventListener("input", dessiner)); new ResizeObserver(dessiner).observe(svg.parentNode);
}
