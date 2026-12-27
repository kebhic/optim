/* Essai de l'optimisation non linéaire, chapitre 2 : choisir le pas d'une descente de gradient sur la carte du séchoir. */
{
  const $ = i => document.getElementById(i), X = x => 34 + 38 * x, Y = y => 214 - 36 * y, n2 = v => v.toLocaleString("fr", { maximumFractionDigits: 2 });
  const f = (x, y) => x + 2 * y + 32 / (x * y), g = (x, y) => [1 - 32 / (x * x * y), 2 - 32 / (x * y * y)];
  // courbe de niveau v : pour chaque x, 2y² − (v − x) y + 32/x = 0
  const niveau = v => {
    const h = [], b = [];
    for (let x = 0.3; x < 14.5; x += 0.01) { const s = v - x, d = s * s - 256 / x; if (s > 0 && d >= 0) { h.push([x, (s + Math.sqrt(d)) / 4]); b.unshift([x, (s - Math.sqrt(d)) / 4]); } }
    return [...h, ...b].map(([x, y]) => `${X(x).toFixed(1)},${Y(y).toFixed(1)}`).join(" ");
  };
  const FOND = [12.2, 13, 14, 16].map(v => `<polygon points="${niveau(v)}" fill="none" stroke="var(--domaine)" stroke-width="1.6"/>`).join("") + [0, 2, 4, 6, 8].map(v => `<text x="${X(v)}" y="232" text-anchor="middle">${v}</text>`).join("") + [1, 2, 3, 4, 5].map(v => `<text x="26" y="${Y(v) + 4}" text-anchor="end">${v}</text>`).join("");
  $("es-l").innerHTML = `<label style="display:block;margin:.6rem 0">Pas : <strong id="es-p"></strong><input type="range" id="es-r" min="0.1" max="1.5" step="0.1" value="0.5" style="display:block;width:100%;max-width:26rem;accent-color:var(--domaine)"></label>`;
  $("es-b").innerHTML = `<button class="bt" type="button" data-b="1">Une étape</button><button class="bt" type="button" data-b="10">Dix étapes</button><button class="bt" type="button" data-b="0">Recommencer</button>`;
  let P, etat;
  const pres = ([x, y]) => Math.max(Math.abs(x - 4), Math.abs(y - 2)) < 0.01;
  const dessiner = () => {
    const [x, y] = P[P.length - 1], k = P.length - 1, pts = P.map(([a, b]) => [X(a).toFixed(1), Y(b).toFixed(1)]);
    $("es-p").textContent = n2(+$("es-r").value);
    $("es-t").innerHTML = `<svg viewBox="0 0 390 240" role="img" aria-label="Carte des coûts et chemin de la descente" style="width:100%;max-width:32rem;height:auto;overflow:hidden;font:12px 'IBM Plex Sans',Arial,sans-serif;fill:var(--texte)"><path d="M34 6V214H386" fill="none" stroke="var(--texte)" stroke-width="1.5"/>${FOND}<circle cx="${X(4)}" cy="${Y(2)}" r="6" fill="var(--optimum)" stroke="var(--suropt)"/><polyline points="${pts.map(p => p.join()).join(" ")}" fill="none" stroke="var(--texte)" stroke-width="1.8"/>${pts.map(([a, b]) => `<circle cx="${a}" cy="${b}" r="3" fill="var(--texte)"/>`).join("")}</svg>`;
    $("es-lu").textContent = `Étape\u00a0${k}. Réglage (${n2(x)}\u00a0; ${n2(y)}). Coût\u00a0: ${n2(f(x, y))}. ` + (etat == "arrive" ? `Arrivé en ${k} étapes. ` + (k <= 16 ? "C’est le meilleur résultat avec un pas fixe de cette liste." : "Peut-on aller plus vite ?") : etat == "sorti" ? "L’étape suivante sort du domaine. Le pas est trop grand." : k >= 60 ? "Soixante étapes, et l’on n’est pas arrivé. Changez de pas." : "");
  };
  const avancer = n => { while (n-- && !etat && P.length <= 60) { const [x, y] = P[P.length - 1], [a, b] = g(x, y), s = +$("es-r").value, q = [x - s * a, y - s * b]; if (Math.min(...q) <= 0) { etat = "sorti"; break; } P.push(q); if (pres(q)) etat = "arrive"; } dessiner(); };
  const debut = () => { P = [[2, 4]]; etat = ""; dessiner(); };
  $("es-r").addEventListener("input", debut);
  $("es-b").addEventListener("click", ev => { const b = ev.target.closest("button"); if (b) +b.dataset.b ? avancer(+b.dataset.b) : debut(); });
  debut();
}
