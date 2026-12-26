/* Essai de la gestion de projet, chapitre 2 : changer la durée d'une tâche et voir la date d'ouverture. */
{
  const $ = i => document.getElementById(i), svg = $("es-svg"), T = [..."ABCDEFGHIJ"], D0 = [3, 4, 8, 2, 6, 5, 3, 2, 4, 1], V = ["", "A", "B", "A", "D", "B", "F", "CE", "B", "GH"], N = ["dessiner les plans", "obtenir l’autorisation", "faire les travaux", "commander les meubles", "attendre la livraison", "recruter l’équipe", "former l’équipe", "installer les meubles", "inscrire les enfants", "passer la visite"];
  const calcul = d => { const s = []; T.forEach((_, i) => s[i] = Math.max(0, ...[...V[i]].map(p => s[T.indexOf(p)] + d[T.indexOf(p)]))); return [s, Math.max(...s.map((v, i) => v + d[i]))]; };
  const jour = k => new Date(Date.UTC(2027, 0, 3 + 7 * k)).toLocaleDateString("fr-FR", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" }), sem = k => `${k} semaine${k > 1 ? "s" : ""}`;
  const dessiner = () => {
    const i = T.indexOf($("es-x").value), d = [...D0]; d[i] = +$("es-d").value; const [s, F] = calcul(d), e = [...d]; e[i]++; const G = calcul(e)[1], W = svg.clientWidth, H = 288, m = Math.max(24, F), X = v => 24 + (W - 34) * v / m;
    $("es-do").textContent = d[i]; svg.setAttribute("height", H); svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    svg.innerHTML = T.map((t, j) => `<text x="12" y="${20 + 25 * j}" text-anchor="middle"${j == i ? ' style="font-weight:600"' : ""}>${t}</text><rect x="${X(s[j]).toFixed(1)}" y="${5 + 25 * j}" width="${(X(s[j] + d[j]) - X(s[j])).toFixed(1)}" height="19" fill="var(--domaine)" fill-opacity="${j == i ? 1 : .4}"/>`).join("") + `<path d="M${X(18).toFixed(1)} 2V256" stroke="var(--texte2)" stroke-width="1.5" stroke-dasharray="4 5"/><path d="M${X(F).toFixed(1)} 2V256" stroke="var(--erreur)" stroke-width="2.5"/><text x="${Math.min(X(F), W - 40).toFixed(1)}" y="276" text-anchor="middle" style="fill:var(--erreur);font-weight:600">fin : ${F}</text>`;
    const z = F - 18;
    $("es-lu").textContent = `Tâche ${T[i]}, ${N[i]} : ${sem(d[i])}. La crèche ouvre le ${jour(F)}, après ${sem(F)}` + (z ? `, soit ${sem(Math.abs(z))} ${z > 0 ? "de retard" : "d’avance"}. ` : ", comme prévu. ") + (G > F ? "Une semaine de plus sur cette tâche retarderait l’ouverture." : "Une semaine de plus sur cette tâche ne changerait pas l’ouverture.");
  };
  $("es-x").addEventListener("change", () => { $("es-d").value = D0[T.indexOf($("es-x").value)]; dessiner(); }); $("es-d").addEventListener("input", dessiner); new ResizeObserver(dessiner).observe(svg.parentNode);
}
