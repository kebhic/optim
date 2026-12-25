/* Essai de l'introduction, chapitre 4 : pousser et tourner la droite de gain de la laiterie. */
{
  const $ = i => document.getElementById(i), svg = $("es-svg"), q = $("es-q"), r = $("es-g"), n = x => x.toLocaleString("fr"), D = [[0, 0], [40, 0], [28, 6], [0, 12]];
  const dessiner = () => {
    const c = +q.value, g = +r.value, W = svg.clientWidth, h = Math.min(260, W * .5 + 40), u = (W - 34) / 48, v = (h - 34) / 21, X = x => (26 + u * x).toFixed(1), Y = y => (h - 24 - v * y).toFixed(1);
    const G = D.map(([x, y]) => g * x + 800 * y), m = Math.max(...G), B = D.filter((_, i) => G[i] == m);
    svg.setAttribute("height", h); svg.setAttribute("viewBox", `0 0 ${W} ${h}`);
    svg.innerHTML = `<polygon points="${D.map(p => X(p[0]) + "," + Y(p[1])).join(" ")}" fill="var(--domaine)" fill-opacity=".3" stroke="var(--domaine)" stroke-width="2"/><path d="M${X(0)} 4V${Y(0)}H${W}" fill="none" stroke="var(--texte)"/><line x1="${X(0)}" y1="${Y(c / 800)}" x2="${X(c / g)}" y2="${Y(0)}" stroke="var(${c > m ? "--erreur" : "--texte"})" stroke-width="3"/>` + (c == m ? B.map(p => `<circle cx="${X(p[0])}" cy="${Y(p[1])}" r="7" fill="var(--optimum)" stroke="var(--suropt)" stroke-width="2"/>`).join("") : "") + [0, 10, 20, 30, 40].map(k => `<text x="${X(k)}" y="${h - 6}" text-anchor="middle">${k}</text>`).join("") + [10, 20].map(k => `<text x="22" y="${+Y(k) + 5}" text-anchor="end">${k}</text>`).join("");
    $("es-v").textContent = n(c); $("es-w").textContent = g;
    $("es-lu").textContent = c > m ? "Aucun plan ne rapporte autant : la droite a quitté le domaine." : c < m ? "Des plans rapportent cette somme. On peut pousser plus loin." : B.length > 1 ? "C’est le maximum. Tous les plans du côté touché le rapportent." : `C’est le maximum. Un seul plan le rapporte : ${B[0][0]} caisse${B[0][0] > 1 ? "s" : ""} de yaourt et ${B[0][1]} de fromage.`;
  };
  q.addEventListener("input", dessiner); r.addEventListener("input", dessiner); new ResizeObserver(dessiner).observe(svg.parentNode);
}
