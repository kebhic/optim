/* Essai des nombres entiers, chapitre 1 : ouvrir des dépôts et comparer le coût avec 37. */
{
  const $ = i => document.getElementById(i), F = [10, 8, 9, 12], C = [[3, 9, 5, 2, 2, 8], [4, 10, 8, 8, 8, 10], [2, 10, 6, 12, 3, 4], [8, 6, 2, 2, 11, 1]], Y = [1, 0, 0, 0];
  $("es-b").innerHTML = F.map((f, i) => `<button class="bt" type="button" data-i="${i}" aria-pressed="false">D${i + 1}</button>`).join("");
  const B = [...$("es-b").children];
  const lire = () => {
    const S = [0, 1, 2, 3].filter(i => Y[i]), o = S.reduce((s, i) => s + F[i], 0), q = C[0].map((_, j) => S.length ? S.reduce((a, i) => C[i][j] < C[a][j] ? i : a) : -1), d = q.reduce((s, i, j) => s + (i < 0 ? 0 : C[i][j]), 0), T = o + d;
    B.forEach((b, i) => { b.setAttribute("aria-pressed", !!Y[i]); b.textContent = `D${i + 1} ${Y[i] ? "ouvert" : "fermé"}`; b.style.background = Y[i] ? "var(--texte)" : "var(--fond)"; b.style.color = Y[i] ? "var(--fond)" : "var(--texte)"; });
    $("es-t").innerHTML = S.length ? `<table style="width:100%;max-width:32rem;table-layout:fixed;margin:.7rem 0 0;text-align:center"><thead><tr>${q.map((_, j) => `<th scope="col" style="text-align:center">C${j + 1}</th>`).join("")}</tr></thead><tbody><tr>${q.map(i => `<td style="text-align:center">D${i + 1}</td>`).join("")}</tr><tr>${q.map((i, j) => `<td style="text-align:center">${C[i][j]}</td>`).join("")}</tr></tbody></table>` : "";
    $("es-lu").textContent = !S.length ? "Tous les dépôts sont fermés. Personne n’est livré." : `Ouvrir : ${o}. Livrer : ${d}. Total : ${T}. ` + (T == 37 ? "Bravo : c’est le meilleur choix." : `C’est ${T - 37} de plus que le meilleur choix.`);
  };
  $("es-b").addEventListener("click", ev => { const b = ev.target.closest("button"); if (!b) return; Y[b.dataset.i] ^= 1; lire(); });
  lire();
}
