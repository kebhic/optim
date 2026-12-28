/* Essai de l'optimisation non linéaire, chapitre 3 : Newton pur et Newton prudent depuis un départ choisi. */
{
  const $ = i => document.getElementById(i), X = x => 34 + 38 * x, Y = y => 214 - 36 * y, n2 = v => v.toLocaleString("fr", { maximumFractionDigits: 2 }).replace("-", "−");
  const f = (x, y) => Math.min(x, y) > 0 ? x + 2 * y + 32 / (x * y) : Infinity, N = ["Chauffage", "Ventilation"];
  const niveau = v => {
    const h = [], b = [];
    for (let x = 0.3; x < 14.5; x += 0.01) { const s = v - x, d = s * s - 256 / x; if (s > 0 && d >= 0) { h.push([x, (s + Math.sqrt(d)) / 4]); b.unshift([x, (s - Math.sqrt(d)) / 4]); } }
    return [...h, ...b].map(([x, y]) => `${X(x).toFixed(1)},${Y(y).toFixed(1)}`).join(" ");
  };
  const FOND = [12.2, 13, 14, 16].map(v => `<polygon points="${niveau(v)}" fill="none" stroke="var(--domaine)" stroke-width="1.6"/>`).join("") + [0, 2, 4, 6, 8].map(v => `<text x="${X(v)}" y="232" text-anchor="middle">${v}</text>`).join("") + [1, 2, 3, 4, 5].map(v => `<text x="26" y="${Y(v) + 4}" text-anchor="end">${v}</text>`).join("");
  const chemin = (x, y, prudent) => {
    const P = [[x, y]];
    while (P.length < 40 && Math.min(x, y) > 0 && Math.max(Math.abs(x - 4), Math.abs(y - 2)) >= 0.01) {
      const u = 1 - 32 / (x * x * y), v = 2 - 32 / (x * y * y), a = 64 / (x ** 3 * y), b = 32 / (x * y) ** 2, c = 64 / (x * y ** 3), D = a * c - b * b, d = (b * v - c * u) / D, e = (b * u - a * v) / D, s = u * d + v * e;
      let t = 1;
      while (prudent && f(x + t * d, y + t * e) > f(x, y) + t * s / 4) t /= 2;
      x += t * d; y += t * e; P.push([x, y]);
    }
    return P;
  };
  const trait = (P, c, w) => { const Q = P.map(([a, b]) => [X(a).toFixed(1), Y(b).toFixed(1)]); return `<polyline points="${Q.map(q => q.join()).join(" ")}" fill="none" stroke="var(--${c})" stroke-width="${w}"/>` + Q.map(([a, b]) => `<circle cx="${a}" cy="${b}" r="3" fill="var(--${c})"/>`).join(""); };
  $("es-l").innerHTML = N.map((n, i) => `<label style="display:block;margin:.6rem 0">${n} : <strong></strong><input type="range" min="${i ? 0.5 : 1}" max="${i ? 5.5 : 9}" step="0.5" style="display:block;width:100%;max-width:26rem;accent-color:var(--domaine)"></label>`).join("");
  const R = [...$("es-l").querySelectorAll("input")], S = [...$("es-l").querySelectorAll("strong")];
  const lire = () => {
    const [x, y] = R.map(r => +r.value), A = chemin(x, y, false), B = chemin(x, y, true), q = A[A.length - 1], pic = Math.max(...A.map(p => f(...p)).filter(isFinite)), et = P => `${P.length - 1} étape${P.length > 2 ? "s" : ""}`;
    S[0].textContent = n2(x); S[1].textContent = n2(y);
    $("es-t").innerHTML = `<svg viewBox="0 0 390 240" role="img" aria-label="Chemins de Newton pur et de Newton prudent sur la carte des coûts" style="width:100%;max-width:32rem;height:auto;overflow:hidden;font:12px 'IBM Plex Sans',Arial,sans-serif;fill:var(--texte)"><path d="M34 6V214H386" fill="none" stroke="var(--texte)" stroke-width="1.5"/>${FOND}<circle cx="${X(4)}" cy="${Y(2)}" r="6" fill="var(--optimum)" stroke="var(--suropt)"/>${trait(A, "erreur", 1.8)}${trait(B, "texte", 1.8)}</svg>`;
    $("es-lu").innerHTML = x == 4 && y == 2 ? "Vous êtes déjà au minimum." : `<strong style="color:var(--erreur)">Newton pur</strong>\u00a0: ${Math.min(...q) <= 0 ? `sort du domaine après ${et(A)}, en (${n2(q[0])}\u00a0; ${n2(q[1])}).` : `arrive en ${et(A)}` + (pic > f(x, y) + 0.005 ? `, mais le coût monte jusqu’à ${n2(pic)}.` : ".")}<br><strong>Newton prudent</strong>\u00a0: arrive en ${et(B)}.`;
  };
  const poser = P => { R.forEach((r, i) => r.value = P[i]); lire(); };
  $("es-l").addEventListener("input", lire);
  $("es-b").innerHTML = [["(2 ; 4)", 2, 4], ["(8 ; 4)", 8, 4], ["(1 ; 1)", 1, 1]].map(([n, a, b]) => `<button class="bt" type="button" data-b="${a} ${b}">${n}</button>`).join("");
  $("es-b").addEventListener("click", ev => { const b = ev.target.closest("button"); if (b) poser(b.dataset.b.split(" ")); });
  poser([2, 4]);
}
