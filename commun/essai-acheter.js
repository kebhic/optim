/* Essai de la gestion de projet, chapitre 5 : acheter des semaines sur les tâches de la crèche. */
{
  const $ = i => document.getElementById(i), svg = $("es-svg"), T = [..."ABCDEFGHIJ"], D = [3, 4, 8, 2, 6, 5, 3, 2, 4, 1], V = ["", "A", "B", "A", "D", "B", "F", "CE", "B", "GH"], G = [1, 0, 3, 1, 2, 2, 1, 1, 1, 0], P = [50, 0, 30, 5, 8, 20, 15, 40, 10, 0], MIN = { 18: 0, 17: 30, 16: 60, 15: 105, 14: 155, 13: 215 }, y = T.map(() => 0), B = {};
  const sem = k => `${k} semaine${k > 1 ? "s" : ""}`, calcul = d => { const s = []; T.forEach((_, i) => s[i] = Math.max(0, ...[...V[i]].map(p => s[T.indexOf(p)] + d[T.indexOf(p)]))); return [s, Math.max(...s.map((v, i) => v + d[i]))]; };
  const dessiner = () => {
    const d = D.map((v, i) => v - y[i]), [s, F] = calcul(d), W = svg.clientWidth, H = 288, X = v => 24 + (W - 50) * v / 18, c = y.reduce((a, k, i) => a + k * P[i], 0);
    for (const i in B) { B[i].textContent = `${T[i]} : ${P[i]} (${y[i]}/${G[i]})`; B[i].setAttribute("aria-label", `Tâche ${T[i]}, ${P[i]} par semaine, ${y[i]} sur ${G[i]} achetée${y[i] > 1 ? "s" : ""}`); }
    svg.setAttribute("height", H); svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    svg.innerHTML = T.map((t, i) => `<text x="12" y="${20 + 25 * i}" text-anchor="middle"${y[i] ? ' style="font-weight:600"' : ""}>${t}</text><rect x="${X(s[i]).toFixed(1)}" y="${5 + 25 * i}" width="${(X(s[i] + d[i]) - X(s[i])).toFixed(1)}" height="19" fill="var(--${y[i] ? "erreur" : "domaine"})" fill-opacity="${y[i] ? .85 : .6}"/>`).join("") + `<path d="M${X(18).toFixed(1)} 2V256" stroke="var(--texte2)" stroke-width="1.5" stroke-dasharray="4 5"/><path d="M${X(F).toFixed(1)} 2V256" stroke="var(--texte)" stroke-width="2.5"/><text x="${Math.min(X(F), W - 30).toFixed(1)}" y="276" text-anchor="middle" style="font-weight:600">fin : ${F}</text>`;
    const e = c - MIN[F]; $("es-lu").textContent = `Le projet dure ${sem(F)}. Vous avez payé ${c} milliers de dinars. ` + (!c ? "Rien n’est encore acheté." : e ? `Le meilleur prix pour ${sem(F)} est ${MIN[F]} : vous payez ${e} de trop.` : F == 15 ? "C’est le meilleur prix, et la date du maire est tenue." : "C’est le meilleur prix pour cette durée.");
  };
  T.forEach((t, i) => { if (!G[i]) return; const b = B[i] = document.createElement("button"); b.type = "button"; b.className = "bt"; b.style.margin = 0; b.addEventListener("click", () => { y[i] = (y[i] + 1) % (G[i] + 1); dessiner(); }); $("es-b").append(b); });
  const r = document.createElement("button"); r.type = "button"; r.className = "bt"; r.style.margin = 0; r.textContent = "Tout rendre"; r.addEventListener("click", () => { y.fill(0); dessiner(); }); $("es-b").append(r); new ResizeObserver(dessiner).observe(svg.parentNode);
}
