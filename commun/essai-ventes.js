/* Essai de l'optimisation non linéaire, chapitre 4 : ajuster a (1 − e^(−bt)) à cinq ventes, à la main puis avec Gauss-Newton. */
{
  const $ = i => document.getElementById(i), T = [1, 2, 3, 4, 6], V = [40, 62, 79, 86, 96], N = ["Niveau maximum a", "Vitesse b"], MIN = [60, 0.1], MAX = [140, 1.2], PAS = [1, 0.01], DEPART = [80, 0.3];
  const X = t => 40 + 52 * t, Y = v => 214 - 1.6 * v, fr = (v, d) => v.toLocaleString("fr", { maximumFractionDigits: d }), m = (a, b, t) => a * (1 - Math.exp(-b * t));
  const somme = (a, b) => T.reduce((s, t, i) => s + (m(a, b, t) - V[i]) ** 2, 0), BON = 4.1406;
  let q = [...DEPART], etapes = 0;
  $("es-l").innerHTML = N.map((n, i) => `<label style="display:block;margin:.6rem 0">${n} : <strong></strong><input type="range" min="${MIN[i]}" max="${MAX[i]}" step="${PAS[i]}" style="display:block;width:100%;max-width:26rem;accent-color:var(--domaine)"></label>`).join("");
  const R = [...$("es-l").querySelectorAll("input")], S = [...$("es-l").querySelectorAll("strong")];
  const dessiner = () => {
    const [a, b] = q, c = somme(a, b), P = [];
    for (let t = 0; t <= 6.6; t += 0.1) P.push(`${X(t).toFixed(1)},${Y(m(a, b, t)).toFixed(1)}`);
    S[0].textContent = fr(a, 1); S[1].textContent = fr(b, 3);
    $("es-t").innerHTML = `<svg viewBox="0 0 390 240" role="img" aria-label="Les cinq ventes et la courbe choisie" style="width:100%;max-width:32rem;height:auto;overflow:hidden;font:12px 'IBM Plex Sans',Arial,sans-serif;fill:var(--texte)"><path d="M40 6V214H386" fill="none" stroke="var(--texte)" stroke-width="1.5"/>${[0, 1, 2, 3, 4, 5, 6].map(t => `<text x="${X(t)}" y="232" text-anchor="middle">${t}</text>`).join("")}${[25, 50, 75, 100, 125].map(v => `<text x="33" y="${Y(v) + 4}" text-anchor="end">${v}</text>`).join("")}${T.map((t, i) => `<path d="M${X(t)} ${Y(V[i])}V${Y(m(a, b, t)).toFixed(1)}" stroke="var(--erreur)" stroke-width="2"/>`).join("")}<polyline points="${P.join(" ")}" fill="none" stroke="var(--domaine)" stroke-width="2.6"/>${T.map((t, i) => `<circle cx="${X(t)}" cy="${Y(V[i])}" r="4.5" fill="var(--texte)"/>`).join("")}</svg>`;
    $("es-lu").textContent = `Somme des carrés des écarts\u00a0: ${fr(c, 2)}. ` + (c < BON + 0.005 ? `C’est le minimum${etapes ? `, atteint en ${etapes} étape${etapes > 1 ? "s" : ""} de Gauss-Newton` : ""}.` : c < 12 ? "Vous êtes tout près. Le minimum est 4,14." : etapes ? `Étape ${etapes} de Gauss-Newton. Continuez.` : "Les traits rouges sont les écarts. Cherchez à les réduire.");
  };
  const poser = () => { R.forEach((r, i) => r.value = q[i]); dessiner(); };
  const gauss = () => {
    let A = 0, B = 0, C = 0, u = 0, v = 0; const [a, b] = q;
    T.forEach((t, i) => { const e = Math.exp(-b * t), j = 1 - e, k = a * t * e, r = m(a, b, t) - V[i]; A += j * j; B += j * k; C += k * k; u += j * r; v += k * r; });
    const D = A * C - B * B, d = [(B * v - C * u) / D, (B * u - A * v) / D]; let s = 1;
    while (s > 1e-6 && (a + s * d[0] <= 0 || b + s * d[1] <= 0 || somme(a + s * d[0], b + s * d[1]) > somme(a, b) + 1e-9)) s /= 2;
    if (s > 1e-6) q = [a + s * d[0], b + s * d[1]];
    if (somme(a, b) > BON + 0.005) etapes++;
    poser();
  };
  $("es-l").addEventListener("input", () => { q = R.map(r => +r.value); etapes = 0; dessiner(); });
  $("es-b").innerHTML = `<button class="bt" type="button" data-b="g">Une étape de Gauss-Newton</button><button class="bt" type="button" data-b="r">Recommencer</button>`;
  $("es-b").addEventListener("click", ev => { const b = ev.target.closest("button"); if (!b) return; if (b.dataset.b == "g") gauss(); else { q = [...DEPART]; etapes = 0; poser(); } });
  poser();
}
