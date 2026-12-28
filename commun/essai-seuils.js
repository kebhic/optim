/* Essai de l'aide multicritère, chapitre 1 : quatre seuils éliminent des sites. */
{
  const $ = i => document.getElementById(i), NOMS = ["A", "B", "C", "D", "E"], SITES = [[55, 20, 110, 4], [60, 22, 130, 6], [70, 30, 90, 7], [70, 10, 100, 8], [30, 22, 90, 4]];
  const S = [["Coût", 25, 75, 5, -1, "millions au plus"], ["Trajet", 10, 30, 2, -1, "minutes au plus"], ["Étals", 80, 130, 10, 1, "au moins"], ["Calme", 3, 9, 1, 1, "au moins"]], LARGE = [75, 30, 80, 3], COURS = [65, 30, 100, 5];
  $("es-l").innerHTML = S.map((c, i) => `<label style="display:block;margin:.6rem 0">${c[0]} : <strong></strong><input type="range" data-i="${i}" min="${c[1]}" max="${c[2]}" step="${c[3]}" value="${LARGE[i]}" style="display:block;width:100%;max-width:26rem;accent-color:var(--domaine)"></label>`).join("");
  const R = [...$("es-l").querySelectorAll("input")], T = [...$("es-l").querySelectorAll("strong")];
  const dessiner = () => {
    const L = R.map(r => +r.value), ok = (v, j) => S[j][4] < 0 ? v <= L[j] : v >= L[j], G = SITES.map(s => s.every(ok)), n = NOMS.filter((_, i) => G[i]);
    L.forEach((v, j) => { T[j].textContent = `${v} ${S[j][5]}`; R[j].setAttribute("aria-valuetext", T[j].textContent); });
    $("es-t").innerHTML = `<table style="width:100%;max-width:30rem;margin:.7rem 0 0"><thead><tr><th scope="col">Site</th>${S.map(c => `<th scope="col" style="text-align:right">${c[0]}</th>`).join("")}</tr></thead><tbody>${SITES.map((s, i) => `<tr><th scope="row"${G[i] ? ' style="color:var(--domaine)"' : ' style="font-weight:400;text-decoration:line-through"'}>${NOMS[i]}</th>${s.map((v, j) => `<td style="text-align:right${ok(v, j) ? "" : ";color:var(--erreur);font-weight:600"}">${v}${ok(v, j) ? "" : "\u00a0✕"}</td>`).join("")}</tr>`).join("")}</tbody></table>`;
    $("es-lu").innerHTML = n.length == 0 ? "Aucun site ne respecte tous les seuils. Desserrez-en un." : n.length == 1 ? `<strong>Il ne reste que ${n[0]}.</strong> Vos seuils ont choisi à votre place.` : `Il reste ${n.length} sites\u00a0: ${n.join(", ")}.` + (G[2] ? " D respecte toujours les mêmes seuils que C\u00a0: C ne sera jamais seul." : "");
  };
  const poser = P => { R.forEach((r, i) => r.value = P[i]); dessiner(); };
  $("es-b").innerHTML = `<button class="bt" type="button" data-b="c">Les seuils du cours</button><button class="bt" type="button" data-b="l">Tout desserrer</button>`;
  $("es-l").addEventListener("input", dessiner);
  $("es-b").addEventListener("click", ev => { const b = ev.target.closest("button"); if (b) poser(b.dataset.b == "c" ? COURS : LARGE); });
  dessiner();
}
