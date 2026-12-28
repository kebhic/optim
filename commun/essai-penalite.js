/* Essai de l'optimisation non linéaire, chapitre 8 : amende au carré et correction du prix, pour le séchoir avec 3x + 2y au plus égal à 10. */
{
  const $ = i => document.getElementById(i), X = x => 34 + 84 * (x - 1), Y = y => 214 - 84 * (y - 1), nb = (v, d) => v.toLocaleString("fr", { minimumFractionDigits: d, maximumFractionDigits: d }).replace("-", "−");
  const f = (x, y) => x + 2 * y + 32 / (x * y), choix = m => { const a = 1 + 3 * m, b = 2 + 2 * m; return [Math.cbrt(32 * b / a ** 2), Math.cbrt(32 * a / b ** 2)]; }, S = m => { const [x, y] = choix(m); return 3 * x + 2 * y - 10; };
  const tour = (mu, M) => { if (mu + M * S(0) <= 0) return [choix(0), 0]; let i = 0, j = mu + 6 * M + 1; for (let k = 0; k < 100; k++) { const m = (i + j) / 2; if (mu + M * S(m) > m) i = m; else j = m; } return [choix(j), j]; };
  const niveau = v => {
    const h = [], b = [];
    for (let x = 0.3; x < 12; x += 0.01) { const s = v - x, d = s * s - 256 / x; if (s > 0 && d >= 0) { h.push([x, (s + Math.sqrt(d)) / 4]); b.unshift([x, (s - Math.sqrt(d)) / 4]); } }
    return [...h, ...b].map(([x, y]) => `${X(x).toFixed(1)},${Y(y).toFixed(1)}`).join(" ");
  };
  const FOND = [12.2, 13, 14, 16].map(v => `<polygon points="${niveau(v)}" fill="none" stroke="var(--domaine)" stroke-width="1.3" opacity=".8"/>`).join(""), AXES = [1, 2, 3, 4, 5].map(v => `<text x="${X(v)}" y="232" text-anchor="middle">${v}</text>`).join("") + [2, 3].map(v => `<text x="26" y="${Y(v) + 4}" text-anchor="end">${v}</text>`).join("");
  let mu = 0, tours = 0, V = [];
  $("es-l").innerHTML = `<label style="display:block;margin:.6rem 0">Amende M : <strong></strong><input type="range" min="-1" max="3" step="0.25" value="0" style="display:block;width:100%;max-width:26rem;accent-color:var(--domaine)"></label>`;
  const R = $("es-l").querySelector("input"), T = $("es-l").querySelector("strong"), M = () => { const m = 10 ** +R.value; return m >= 10 ? Math.round(m) : Math.round(m * 100) / 100; };
  const dessiner = () => {
    const m = M(), [p, n] = tour(mu, m), e = S(n), pt = (q, c, r) => `<circle cx="${X(q[0]).toFixed(1)}" cy="${Y(q[1]).toFixed(1)}" r="${r}" fill="var(--${c})"/>`;
    T.textContent = m.toLocaleString("fr"); R.setAttribute("aria-valuetext", `amende ${m}`);
    $("es-t").innerHTML = `<svg viewBox="0 0 390 240" role="img" aria-label="Carte des coûts : le point choisi, selon l'amende et le prix" style="width:100%;max-width:32rem;height:auto;overflow:hidden;font:12px 'IBM Plex Sans',Arial,sans-serif;fill:var(--texte)"><defs><clipPath id="es-c"><rect x="34" y="4" width="352" height="210"/></clipPath></defs><g clip-path="url(#es-c)"><polygon points="${X(0)},${Y(5)} ${X(10 / 3)},${Y(0)} ${X(9)},${Y(0)} ${X(9)},${Y(9)} ${X(0)},${Y(9)}" fill="var(--texte2)" fill-opacity=".2"/>${FOND}<path d="M${X(0)} ${Y(5)}L${X(10 / 3)} ${Y(0)}" stroke="var(--erreur)" stroke-width="2.4"/><circle cx="${X(4)}" cy="${Y(2)}" r="6.5" fill="var(--optimum)" stroke="var(--suropt)"/>${V.map(q => pt(q, "texte2", 3.5)).join("")}${pt(p, "texte", 5)}</g><path d="M34 6V214H386" fill="none" stroke="var(--texte)" stroke-width="1.5"/>${AXES}</svg>`;
    $("es-lu").innerHTML = `Prix fixé\u00a0: ${nb(mu, 3)}${tours ? `, après ${tours} correction${tours > 1 ? "s" : ""}` : ""}. Réglage choisi\u00a0: (${nb(p[0], 3)}\u00a0; ${nb(p[1], 3)}). Dépassement\u00a0: ${nb(Math.max(0, e), 3)}. <strong>Nouveau prix estimé\u00a0: ${nb(n, 3)}</strong>. ` + (Math.abs(e) < 0.0015 ? "La limite est respectée, à 0,001 près." : tours ? "Corrigez encore le prix." : m > 200 ? "Le dépassement est petit, mais le creux est devenu très étroit." : "Il reste une faute.");
    return [p, n];
  };
  $("es-l").addEventListener("input", dessiner);
  $("es-b").innerHTML = `<button class="bt" type="button" data-b="c">Corriger le prix</button><button class="bt" type="button" data-b="r">Remettre le prix à zéro</button>`;
  $("es-b").addEventListener("click", ev => { const b = ev.target.closest("button"); if (!b) return; if (b.dataset.b == "c") { const [p, n] = tour(mu, M()); V.push(p); mu = n; tours++; } else { mu = tours = 0; V = []; } dessiner(); });
  dessiner();
}
