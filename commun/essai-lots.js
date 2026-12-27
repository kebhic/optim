/* Essai des nombres entiers, chapitre 9 : choisir les semaines de lancement d'une usine, et chercher le plan le moins cher. */
{
  const $ = i => document.getElementById(i), D = [40, 50, 40, 60, 40], F = 120, H = 2, BON = [1, 1, 0, 1, 0];
  let S = [1, 0, 0, 0, 0];
  const montrer = () => {
    $("es-l").innerHTML = D.map((_, t) => `<button class="bt" type="button" data-t="${t}" aria-pressed="${!!S[t]}"${t ? "" : " disabled"}${S[t] ? ' style="background:var(--texte);color:var(--fond);opacity:1"' : ""}>Semaine ${t + 1}</button>`).join("");
    const x = D.map(() => 0), s = []; let a = 0, r = 0;
    D.forEach((d, t) => { if (S[t]) a = t; x[a] += d; }); D.forEach((d, t) => { r += x[t] - d; s.push(r); });
    const n = S.reduce((u, v) => u + v), g = H * s.reduce((u, v) => u + v), z = F * n + g;
    $("es-t").innerHTML = `<table style="width:100%;max-width:32rem;margin:.7rem 0 0"><thead><tr><th scope="col">Semaine</th>${D.map((_, t) => `<th scope="col" style="text-align:right">${t + 1}</th>`).join("")}</tr></thead><tbody>${[["Vente", D], ["Lot", x], ["Stock", s]].map(([k, v]) => `<tr><th scope="row">${k}</th>${v.map(w => `<td style="text-align:right">${w}</td>`).join("")}</tr>`).join("")}</tbody></table>`;
    $("es-lu").textContent = `Lancer : ${F * n}. Garder : ${g}. Total : ${z.toLocaleString("fr")}. ` + (z == 520 ? "Bravo : c’est le meilleur plan." : "On peut payer moins.");
  };
  $("es-l").addEventListener("click", ev => { const b = ev.target.closest("button"); if (!b || b.disabled) return; const t = +b.dataset.t; S[t] = 1 - S[t]; montrer(); $("es-l").children[t].focus(); });
  $("es-b").innerHTML = `<button class="bt" type="button" data-b="v">Voir le meilleur plan</button><button class="bt" type="button" data-b="r">Recommencer</button>`;
  $("es-b").addEventListener("click", ev => { const b = ev.target.closest("button"); if (!b) return; S = b.dataset.b == "v" ? [...BON] : [1, 0, 0, 0, 0]; montrer(); });
  montrer();
}
