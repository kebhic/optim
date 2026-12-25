/* Essai de la programmation linéaire, chapitre 4 : l'amende par lot manquant et le premier contrat. */
{
  const $ = i => document.getElementById(i), svg = $("es-svg"), n = v => (Math.round(v * 100) / 100 || 0).toLocaleString("fr").replace("-", "−"), lots = v => `${n(v)} lot${v >= 2 ? "s" : ""}`;
  /* colonnes : x1 x2 x3 e1 e2 e3 s1 s2 a1 a2, puis le nombre de droite */
  const resoudre = (M, c) => {
    const T = [[1, 2, 1, 1, 0, 0, 0, 0, 0, 0, 40], [1, 3, 2, 0, 1, 0, 0, 0, 0, 0, 70], [1, 3, 1, 0, 0, 1, 0, 0, 0, 0, 80], [0, 1, 0, 0, 0, 0, -1, 0, 1, 0, c], [1, 1, 0, 0, 0, 0, 0, -1, 0, 1, 15], [4 + M, 9 + 2 * M, 6, 0, 0, 0, -M, -M, 0, 0, 0]], base = [3, 4, 5, 8, 9];
    for (let t = 0; t < 60; t++) {
      const k = T[5].findIndex((r, j) => j < 10 && r > 1e-9); if (k < 0) break; let s = -1, m = Infinity;
      for (let i = 0; i < 5; i++) if (T[i][k] > 1e-9) { const q = T[i][10] / T[i][k]; if (q < m - 1e-9 || (q < m + 1e-9 && base[i] < base[s])) { m = q; s = i; } }
      const p = T[s][k]; T[s] = T[s].map(v => v / p); T.forEach((l, i) => { if (i != s) { const f = l[k]; T[i] = l.map((v, j) => v - f * T[s][j]); } }); base[s] = k;
    }
    return [0, 1, 2].map(j => { const i = base.indexOf(j); return i < 0 ? 0 : T[i][10]; });
  };
  const dessiner = () => {
    const M = +$("es-m").value, c = +$("es-c").value, x = resoudre(M, c), g = 4 * x[0] + 9 * x[1] + 6 * x[2], L = [["Concentré", x[1], c], ["Jus et concentré", x[0] + x[1], 15]], u = L.reduce((t, l) => t + Math.max(0, l[2] - l[1]), 0);
    $("es-mo").textContent = n(M); $("es-co").textContent = c;
    const W = svg.clientWidth, f = (W - 16) / 41, h = 176; svg.setAttribute("height", h); svg.setAttribute("viewBox", `0 0 ${W} ${h}`);
    svg.innerHTML = L.map(([t, v, d], i) => { const y = 30 + 84 * i, ok = v > d - 1e-6; return `<text x="8" y="${y - 9}" fill="var(--texte)" font-size="15">${t} : ${n(v)} sur ${d}</text><rect x="8" y="${y}" width="${40 * f}" height="30" fill="none" stroke="var(--texte2)"/><rect x="8" y="${y}" width="${v * f}" height="30" fill="var(--domaine)" fill-opacity=".6"/>` + (ok ? "" : `<rect x="${8 + v * f}" y="${y}" width="${(d - v) * f}" height="30" fill="var(--erreur)" fill-opacity=".45"/>`) + `<path d="M${8 + d * f} ${y - 5}v40" stroke="var(--texte)" stroke-width="3"/>`; }).join("");
    $("es-lu").textContent = `Plan : ${n(x[0])} de jus, ${n(x[1])} de concentré, ${n(x[2])} de sauce. Gain : ${n(g)}. ` + (u < 1e-6 ? "Les deux contrats sont respectés." : `Il manque ${lots(u)}, et l’amende est de ${n(M * u)}. ` + (c > 20 ? "Avec 40 tonnes de tomates, on ne peut pas dépasser 20 lots de concentré : aucune amende n’y changera rien." : "L’usine préfère payer."));
  };
  ["es-m", "es-c"].forEach(i => $(i).addEventListener("input", dessiner)); new ResizeObserver(dessiner).observe(svg.parentNode);
}
