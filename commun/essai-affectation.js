/* Essai des graphes, chapitre 7 : choisir une réparation par technicien et comparer le total avec 12. */
{
  const $ = i => document.getElementById(i), C = [[7, 3, 5, 4], [2, 7, 3, 5], [2, 3, 5, 8], [9, 7, 3, 6]], U = "ABCD", TOUR = [1, 0, 2, 3]; let X = [null, null, null, null];
  $("es-t").innerHTML = `<table style="width:100%;max-width:30rem;table-layout:fixed;margin:.7rem 0 0"><thead><tr><th scope="col" style="width:1.8rem"><span class="visually-hidden">Technicien</span></th>${TOUR.map((_, j) => `<th scope="col" style="text-align:center">R${j + 1}</th>`).join("")}</tr></thead><tbody>${C.map((l, i) => `<tr><th scope="row">${U[i]}</th>${l.map((c, j) => `<td style="padding:2px"><button type="button" data-i="${i}" data-j="${j}" aria-pressed="false" aria-label="${U[i]} fait R${j + 1}, ${c} heures" style="width:100%;min-height:2.75rem;font:inherit;cursor:pointer">${c}</button></td>`).join("")}</tr>`).join("")}</tbody></table>`;
  $("es-b").innerHTML = `<button class="bt" type="button" data-p="t">Chacun son tour</button><button class="bt" type="button" data-p="0">Vider</button>`;
  const T = [...$("es-t").querySelectorAll("button")];
  const lire = () => {
    const n = X.filter(j => j !== null).length, deux = X.filter((j, i) => j !== null && X.some((k, r) => r != i && k === j)), s = X.reduce((a, j, i) => a + (j === null ? 0 : C[i][j]), 0);
    for (const b of T) { const i = +b.dataset.i, j = +b.dataset.j, o = X[i] === j, f = o && deux.includes(j); b.setAttribute("aria-pressed", o); b.style.background = f ? "var(--erreur)" : o ? "var(--texte)" : "var(--fond)"; b.style.color = o ? "var(--fond)" : "var(--texte)"; b.style.border = "1px solid var(--texte2)"; b.style.fontWeight = o ? 600 : 400; }
    $("es-lu").textContent = `Total : ${s} heure${s > 1 ? "s" : ""}. ` + (deux.length ? `Deux personnes font R${deux[0] + 1}. Une seule suffit.` : n < 4 ? `Il reste ${4 - n} technicien${4 - n > 1 ? "s" : ""} à placer.` : s == 12 ? "Bravo : c’est le meilleur choix. Personne ne peut faire moins." : `Le choix est possible. Mais il prend ${s - 12} heure${s - 12 > 1 ? "s" : ""} de trop.`);
  };
  $("es-t").addEventListener("click", ev => { const b = ev.target.closest("button"); if (!b) return; const i = +b.dataset.i, j = +b.dataset.j; X[i] = X[i] === j ? null : j; lire(); });
  $("es-b").addEventListener("click", ev => { const b = ev.target.closest("button"); if (!b) return; X = b.dataset.p == "t" ? [...TOUR] : [null, null, null, null]; lire(); });
  lire();
}
