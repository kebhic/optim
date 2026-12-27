/* Essai des nombres entiers, chapitre 2 : proposer six prix permis et chercher la plus grande somme. */
{
  const $ = i => document.getElementById(i), F = [10, 8, 9, 12], C = [[3, 9, 5, 2, 2, 8], [4, 10, 8, 8, 8, 10], [2, 10, 6, 12, 3, 4], [8, 6, 2, 2, 11, 1]], BAS = [2, 6, 2, 2, 2, 1], BON = [4, 9, 6, 3, 9, 5];
  $("es-t").innerHTML = `<table style="width:100%;max-width:32rem;table-layout:fixed;margin:.7rem 0 0;text-align:center"><thead><tr>${BAS.map((_, j) => `<th scope="col" style="text-align:center">C${j + 1}</th>`).join("")}</tr></thead><tbody><tr>${BAS.map((v, j) => `<td style="padding:1px"><input type="number" min="0" max="20" step="1" value="${v}" inputmode="numeric" data-j="${j}" aria-label="Prix de C${j + 1}" style="width:100%;font:inherit;padding:.4em .1em;text-align:center;background:var(--fond);color:var(--texte);border:1px solid var(--texte2)"></td>`).join("")}</tr></tbody></table>`;
  $("es-b").innerHTML = `<button class="bt" type="button" data-p="0">Recommencer</button><button class="bt" type="button" data-p="1">Voir une solution</button>`;
  const T = [...$("es-t").querySelectorAll("input")], n = x => x.toLocaleString("fr");
  const lire = () => {
    const v = T.map(t => Math.max(0, +t.value || 0)), g = C.map(l => l.reduce((s, c, j) => s + Math.max(0, v[j] - c), 0)), S = v.reduce((a, b) => a + b), mal = F.map((f, i) => i).filter(i => g[i] > F[i] + 1e-9);
    $("es-g").innerHTML = `<table style="width:100%;max-width:32rem;margin:.7rem 0 0"><thead><tr><th scope="col">Dépôt</th><th scope="col">Gain</th><th scope="col">Ouvrir</th></tr></thead><tbody>${F.map((f, i) => `<tr${mal.includes(i) ? ' style="color:var(--erreur)"' : ""}><th scope="row">D${i + 1}</th><td>${n(g[i])}</td><td>${f}</td></tr>`).join("")}</tbody></table>`;
    $("es-lu").textContent = `Somme des prix : ${n(S)}. ` + (mal.length ? `D${mal[0] + 1} gagne trop : ces prix ne prouvent rien.` : S > 35.999 ? "Bravo : c’est la meilleure limite. Personne ne peut faire moins de 36." : `Ces prix sont permis. Personne ne peut faire moins de ${n(S)}.`);
  };
  $("es-t").addEventListener("input", lire);
  $("es-b").addEventListener("click", ev => { const b = ev.target.closest("button"); if (!b) return; const P = b.dataset.p == "1" ? BON : BAS; T.forEach((t, j) => t.value = P[j]); lire(); });
  lire();
}
