/* Essai des nombres entiers, chapitre 7 : ouvrir des centres pour servir six quartiers, au moins une fois ou exactement une fois. */
{
  const $ = i => document.getElementById(i), C = [2, 7, 3, 4, 3, 2], A = [[2, 3, 4], [3, 4, 6], [1, 2, 5], [4, 5, 6], [1, 3], [1, 2]], M = [8, 10], R = ["S1, S4 et S6", "S2 et S3"];
  let un = 0, S = C.map(() => false), voir = false;
  const plein = ' style="background:var(--texte);color:var(--fond)"', liste = q => q.length < 2 ? q.join("") : q.slice(0, -1).join(", ") + " et " + q[q.length - 1];
  const montrer = () => {
    $("es-m").innerHTML = ["Au moins une fois", "Exactement une fois"].map((s, k) => `<button class="bt" type="button" data-m="${k}" aria-pressed="${un == k}"${un == k ? plein : ""}>${s}</button>`).join("");
    $("es-l").innerHTML = C.map((c, k) => `<button class="bt" type="button" data-k="${k}" aria-pressed="${S[k]}"${S[k] ? plein : ""}>S${k + 1} : coût ${c}, sert ${A[k].map(q => "Q" + q).join(" ")}</button>`).join("");
    const n = [1, 2, 3, 4, 5, 6].map(q => A.reduce((s, a, k) => s + (S[k] && a.includes(q) ? 1 : 0), 0)), c = C.reduce((s, v, k) => s + (S[k] ? v : 0), 0);
    $("es-t").innerHTML = `<div style="display:grid;grid-template-columns:repeat(6,1fr);gap:4px;max-width:26rem">${n.map((v, i) => `<div style="text-align:center;padding:.35rem 0;border:2px solid var(--${v ? un && v > 1 ? "erreur" : "domaine" : "texte2"});${v && !(un && v > 1) ? "background:var(--domaine);color:var(--fond)" : ""}"><strong>Q${i + 1}</strong><br>${v} fois</div>`).join("")}</div>`;
    const non = n.flatMap((v, i) => v ? [] : ["Q" + (i + 1)]), trop = n.flatMap((v, i) => un && v > 1 ? ["Q" + (i + 1)] : []);
    $("es-lu").textContent = `Coût : ${c}. ` + (non.length ? `Il manque ${liste(non)}. ` : "") + (trop.length ? `Servi plusieurs fois : ${liste(trop)}. ` : "") + (!non.length && !trop.length ? c == M[un] ? "Bravo : c’est le meilleur choix." : "Tout est servi, mais on peut payer moins. " : "") + (voir ? `Le meilleur choix est ${R[un]}, pour ${M[un]}.` : "");
  };
  $("es-m").addEventListener("click", ev => { const b = ev.target.closest("button"); if (!b) return; un = +b.dataset.m; voir = false; montrer(); $("es-m").children[un].focus(); });
  $("es-l").addEventListener("click", ev => { const b = ev.target.closest("button"); if (!b) return; const k = +b.dataset.k; S[k] = !S[k]; montrer(); $("es-l").children[k].focus(); });
  $("es-b").innerHTML = `<button class="bt" type="button" data-b="v">Voir le meilleur choix</button><button class="bt" type="button" data-b="r">Recommencer</button>`;
  $("es-b").addEventListener("click", ev => { const b = ev.target.closest("button"); if (!b) return; if (b.dataset.b == "v") voir = true; else { S = S.map(() => false); voir = false; } montrer(); });
  montrer();
}
