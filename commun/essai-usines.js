/* Essai des graphes, chapitre 6 : remplir le tableau de transport, contrôler les totaux et comparer le coût avec 310. */
{
  const $ = i => document.getElementById(i), C = [[2, 8, 8, 4], [6, 5, 1, 9], [9, 4, 8, 1]], O = [60, 30, 30], D = [30, 10, 40, 40], U = "ABC", COIN = [[30, 10, 20, 0], [0, 0, 20, 10], [0, 0, 0, 30]], MOINS = [[30, 10, 10, 10], [0, 0, 30, 0], [0, 0, 0, 30]], VIDE = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]];
  $("es-t").innerHTML = `<table style="width:100%;table-layout:fixed;margin:.7rem 0 0"><thead><tr><th scope="col" style="width:1.6rem"><span class="visually-hidden">Usine</span></th>${D.map((_, j) => `<th scope="col">V${j + 1}</th>`).join("")}<th scope="col" style="width:3.4rem;padding-left:.5rem">Offre</th></tr></thead><tbody>${C.map((l, i) => `<tr><th scope="row">${U[i]}</th>${l.map((c, j) => `<td><small>${c}</small><input type="number" min="0" max="60" step="5" value="0" inputmode="numeric" data-i="${i}" data-j="${j}" aria-label="Tonnes de ${U[i]} vers la ville ${j + 1}, coût ${c}" style="width:100%;font:inherit;padding:.2em .1em;text-align:center;background:var(--fond);color:var(--texte);border:1px solid var(--texte2)"></td>`).join("")}<td id="es-o${i}" style="padding-left:.5rem;vertical-align:bottom"></td></tr>`).join("")}</tbody><tfoot><tr><th scope="row"><span class="visually-hidden">Demande</span></th>${D.map((_, j) => `<td id="es-d${j}" style="font-size:.78em"></td>`).join("")}<td></td></tr></tfoot></table>`;
  $("es-b").innerHTML = `<button class="bt" type="button" data-p="c">Coin nord-ouest</button><button class="bt" type="button" data-p="m">Moindre coût</button><button class="bt" type="button" data-p="0">Vider</button>`;
  const T = [...$("es-t").querySelectorAll("input")], signe = (e, v, b) => { e.textContent = `${v}/${b}`; e.style.color = v == b ? "" : "var(--erreur)"; };
  const lire = () => {
    const X = VIDE.map(l => [...l]); for (const t of T) X[t.dataset.i][t.dataset.j] = Math.max(0, +t.value || 0);
    const L = X.map(l => l.reduce((a, b) => a + b)), K = D.map((_, j) => X.reduce((s, l) => s + l[j], 0)), cout = X.flatMap((l, i) => l.map((x, j) => x * C[i][j])).reduce((a, b) => a + b), n = X.flat().filter(x => x > 0).length, juste = L.every((v, i) => v == O[i]) && K.every((v, j) => v == D[j]);
    L.forEach((v, i) => signe($(`es-o${i}`), v, O[i])); K.forEach((v, j) => signe($(`es-d${j}`), v, D[j]));
    $("es-lu").textContent = `Coût : ${cout.toLocaleString("fr")}. ` + (!juste ? "Les totaux en rouge ne sont pas encore bons." : cout == 310 ? "Bravo : c’est le meilleur plan. Personne ne peut payer moins." : `Le plan est possible, avec ${n} routes. Mais il coûte ${(cout - 310).toLocaleString("fr")} de trop.`);
  };
  $("es-t").addEventListener("input", lire);
  $("es-b").addEventListener("click", ev => { const b = ev.target.closest("button"); if (!b) return; const P = { c: COIN, m: MOINS, 0: VIDE }[b.dataset.p]; for (const t of T) t.value = P[t.dataset.i][t.dataset.j]; lire(); });
  lire();
}
