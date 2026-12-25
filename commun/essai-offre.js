/* Essai de la programmation linéaire, chapitre 6 : fixer trois prix, voir si la directrice accepte. */
{
  const $ = i => document.getElementById(i), svg = $("es-svg"), N = ["Jus", "Concentré", "Sauce"], K = [[1, 1, 1], [2, 3, 3], [1, 2, 1]], G = [4, 9, 6], b = [40, 70, 80], n = v => v.toLocaleString("fr");
  const dessiner = () => {
    const y = [1, 2, 3].map(i => +$("es-" + i).value), v = K.map(k => k.reduce((t, q, i) => t + q * y[i], 0)), T = b.reduce((t, q, i) => t + q * y[i], 0), W = svg.clientWidth, h = 232, m = 20, f = (W - 16) / m, non = N.filter((_, j) => v[j] < G[j] - 1e-9);
    y.forEach((q, i) => $(`es-${i + 1}o`).textContent = n(q)); svg.setAttribute("height", h); svg.setAttribute("viewBox", `0 0 ${W} ${h}`);
    svg.innerHTML = N.map((t, j) => { const Y = 28 + 74 * j, ok = v[j] >= G[j] - 1e-9; return `<text x="8" y="${Y - 9}">${t} : offre ${n(v[j])}, gain ${n(G[j])}</text><rect x="8" y="${Y}" width="${(Math.min(v[j], m) * f).toFixed(1)}" height="28" fill="var(${ok ? "--domaine" : "--erreur"})" fill-opacity=".6"/><path d="M${(8 + G[j] * f).toFixed(1)} ${Y - 5}v38" stroke="var(--texte)" stroke-width="3"/>`; }).join("");
    $("es-lu").textContent = non.length ? `Offre refusée : la directrice préfère fabriquer ${non.map(t => ({ Jus: "du jus", Concentré: "du concentré", Sauce: "de la sauce" })[t]).join(", ").replace(/, ([^,]*)$/, " et $1")}.` : `Offre acceptée. L’acheteur paie ${n(T)}. ` + (T == 220 ? "C’est le minimum : le gain de l’usine est aussi de 220." : `Il peut payer moins : le minimum est 220.`);
  };
  [1, 2, 3].forEach(i => $("es-" + i).addEventListener("input", dessiner)); new ResizeObserver(dessiner).observe(svg.parentNode);
}
