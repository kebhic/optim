/* Essai des nombres entiers, chapitre 10 : allumer des centrales et régler leur puissance pour fournir 60 mégawatts. */
{
  const $ = i => document.getElementById(i), N = ["A", "B", "C"], F = [160, 280, 80], B = [5, 7, 7], Q = [0.1, 0.2, 0.1], U = [40, 60, 60], D = 60, DEPART = [0, 0, 60], BON = [35, 0, 25];
  $("es-l").innerHTML = N.map((n, i) => `<label style="display:block;margin:.6rem 0">Centrale ${n} : <strong data-n="${i}"></strong><input type="range" data-i="${i}" min="0" max="${U[i]}" step="1" style="display:block;width:100%;max-width:26rem;accent-color:var(--domaine)"></label>`).join("");
  const R = [...$("es-l").querySelectorAll("input")], S = [...$("es-l").querySelectorAll("strong")], n1 = v => v.toLocaleString("fr", { maximumFractionDigits: 1 });
  const lire = () => {
    const p = R.map(r => +r.value), t = p.reduce((a, b) => a + b), c = p.reduce((s, v, i) => s + (v ? F[i] + B[i] * v + Q[i] * v * v : 0), 0);
    p.forEach((v, i) => S[i].textContent = v ? `${v} MW` : "éteinte");
    $("es-t").innerHTML = `<table style="width:100%;max-width:26rem;margin:.7rem 0 0"><thead><tr><th scope="col">Centrale</th><th scope="col" style="text-align:right">Coût</th><th scope="col" style="text-align:right">Un MW de plus</th></tr></thead><tbody>${p.map((v, i) => `<tr><th scope="row">${N[i]}</th><td style="text-align:right">${v ? n1(F[i] + B[i] * v + Q[i] * v * v) : 0}</td><td style="text-align:right">${!v ? "–" : v == U[i] ? "au maximum" : n1(B[i] + 2 * Q[i] * v)}</td></tr>`).join("")}</tbody></table>`;
    $("es-lu").textContent = `Puissance\u00a0: ${t} sur ${D}. Coût\u00a0: ${n1(c)}. ` + (t < D ? `Il manque ${D - t} MW.` : t > D ? `Il y a ${t - D} MW de trop.` : Math.abs(c - 775) < 1e-6 ? "Bravo : c’est le meilleur plan." : "Ce plan est possible, mais on peut payer moins.");
  };
  const poser = P => { R.forEach((r, i) => r.value = P[i]); lire(); };
  $("es-l").addEventListener("input", lire);
  $("es-b").innerHTML = `<button class="bt" type="button" data-b="v">Voir le meilleur plan</button><button class="bt" type="button" data-b="r">Recommencer</button>`;
  $("es-b").addEventListener("click", ev => { const b = ev.target.closest("button"); if (b) poser(b.dataset.b == "v" ? BON : DEPART); });
  poser(DEPART);
}
