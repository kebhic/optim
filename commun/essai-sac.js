/* Essai des nombres entiers, chapitre 6 : choisir des projets avec un budget, et comparer avec le meilleur choix. */
{
  const $ = i => document.getElementById(i), P = [2, 2, 4, 6, 3], G = [14, 12, 17, 21, 8];
  const V = Array(18).fill(0); P.forEach((p, k) => { for (let b = 17; b >= p; b--) V[b] = Math.max(V[b], V[b - p] + G[k]); });
  let B = 10, S = [false, false, false, false, false], voir = false;
  $("es-t").innerHTML = `<label style="display:block;margin:.7rem 0">Budget : <strong id="es-n"></strong><input type="range" id="es-r" min="0" max="17" step="1" value="10" style="display:block;width:100%;max-width:26rem;accent-color:var(--domaine)"></label>`;
  const montrer = () => {
    $("es-n").textContent = `${B} million${B > 1 ? "s" : ""}`;
    $("es-l").innerHTML = P.map((p, k) => `<button class="bt" type="button" data-k="${k}" aria-pressed="${S[k]}"${S[k] ? ' style="background:var(--texte);color:var(--fond)"' : ""}>P${k + 1} : coût ${p}, gain ${G[k]}</button>`).join("");
    const c = S.reduce((s, v, k) => s + (v ? P[k] : 0), 0), g = S.reduce((s, v, k) => s + (v ? G[k] : 0), 0);
    $("es-lu").textContent = `Coût : ${c}. Gain : ${g}. ` + (c > B ? `C’est trop cher de ${c - B}.` : g == V[B] ? "Bravo : c’est le meilleur choix pour ce budget." : voir ? `Le meilleur gain est ${V[B]}.` : "On peut faire mieux.");
  };
  $("es-r").addEventListener("input", ev => { B = +ev.target.value; voir = false; montrer(); });
  $("es-l").addEventListener("click", ev => { const b = ev.target.closest("button"); if (!b) return; const k = +b.dataset.k; S[k] = !S[k]; montrer(); $("es-l").children[k].focus(); });
  $("es-b").innerHTML = `<button class="bt" type="button" data-b="v">Voir le meilleur gain</button><button class="bt" type="button" data-b="r">Recommencer</button>`;
  $("es-b").addEventListener("click", ev => { const b = ev.target.closest("button"); if (!b) return; if (b.dataset.b == "v") voir = true; else { S = S.map(() => false); voir = false; B = 10; $("es-r").value = 10; } montrer(); });
  montrer();
}
