/* Essai des graphes, chapitre 8 : donner un stage à chaque étudiant, avec les accords du chapitre. */
{
  const $ = i => document.getElementById(i), G = { A: [1, 2], B: [1, 4, 5], C: [3], D: [3, 4], E: [3, 4] }, DEBUT = { A: 1, B: 4, C: 3 }; let X = {};
  $("es-t").innerHTML = `<table style="width:100%;max-width:32rem;table-layout:fixed;margin:.7rem 0 0"><thead><tr><th scope="col" style="width:1.6rem"><span class="visually-hidden">Étudiant</span></th>${[1, 2, 3, 4, 5].map(s => `<th scope="col" style="text-align:center">S${s}</th>`).join("")}</tr></thead><tbody>${Object.keys(G).map(x => `<tr><th scope="row">${x}</th>${[1, 2, 3, 4, 5].map(s => G[x].includes(s) ? `<td style="padding:2px"><button type="button" data-x="${x}" data-s="${s}" aria-pressed="false" aria-label="${x} prend S${s}" style="width:100%;min-height:2.75rem;font:inherit;cursor:pointer">S${s}</button></td>` : `<td style="padding:2px;text-align:center;color:var(--texte2)">×<span class="visually-hidden"> pas d'accord</span></td>`).join("")}</tr>`).join("")}</tbody></table>`;
  $("es-b").innerHTML = `<button class="bt" type="button" data-p="d">Premier arrivé</button><button class="bt" type="button" data-p="0">Vider</button>`;
  const T = [...$("es-t").querySelectorAll("button")];
  const lire = () => {
    const v = Object.values(X), deux = v.filter((s, i) => v.indexOf(s) != i), n = v.length;
    for (const b of T) { const o = X[b.dataset.x] === +b.dataset.s, f = o && deux.includes(+b.dataset.s); b.setAttribute("aria-pressed", o); b.style.background = f ? "var(--erreur)" : o ? "var(--texte)" : "var(--fond)"; b.style.color = o ? "var(--fond)" : "var(--texte)"; b.style.border = "1px solid var(--texte2)"; b.style.fontWeight = o ? 600 : 400; }
    $("es-lu").textContent = deux.length ? `Il y a deux étudiants en S${deux[0]}. Le stage prend une seule personne.` : n < 4 ? `Étudiants placés : ${n}. On peut faire mieux.` : "Étudiants placés : 4. Bravo : c’est le maximum. C, D et E ont seulement S3 et S4.";
  };
  $("es-t").addEventListener("click", ev => { const b = ev.target.closest("button"); if (!b) return; const { x, s } = b.dataset; if (X[x] === +s) delete X[x]; else X[x] = +s; lire(); });
  $("es-b").addEventListener("click", ev => { const b = ev.target.closest("button"); if (!b) return; X = b.dataset.p == "d" ? { ...DEBUT } : {}; lire(); });
  lire();
}
