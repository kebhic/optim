/* Essai de l'optimisation non linéaire, chapitre 1 : régler le séchoir en suivant les pentes. */
{
  const $ = i => document.getElementById(i), N = ["Chauffage", "Ventilation"], MIN = [1, 0.5], MAX = [9, 6], DEPART = [2, 4], BON = [4, 2];
  const n2 = v => (Math.abs(v) < 0.005 ? 0 : v).toLocaleString("fr", { maximumFractionDigits: 2 }).replace("-", "−");
  $("es-l").innerHTML = N.map((n, i) => `<label style="display:block;margin:.6rem 0">${n} : <strong data-n="${i}"></strong><input type="range" data-i="${i}" min="${MIN[i]}" max="${MAX[i]}" step="0.1" style="display:block;width:100%;max-width:26rem;accent-color:var(--domaine)"></label>`).join("");
  const R = [...$("es-l").querySelectorAll("input")], S = [...$("es-l").querySelectorAll("strong")];
  const sens = p => Math.abs(p) < 0.005 ? "garder" : p < 0 ? "monter" : "baisser";
  const lire = () => {
    const [x, y] = R.map(r => +r.value), P = [x, 2 * y, 32 / (x * y)], c = P[0] + P[1] + P[2], g = [1 - 32 / (x * x * y), 2 - 32 / (x * y * y)];
    S[0].textContent = n2(x); S[1].textContent = n2(y);
    $("es-t").innerHTML = `<table style="width:100%;max-width:26rem;margin:.7rem 0 0"><thead><tr><th scope="col">Réglage</th><th scope="col" style="text-align:right">Pente</th><th scope="col" style="text-align:right">Conseil</th></tr></thead><tbody>${g.map((p, i) => `<tr><th scope="row">${N[i]}</th><td style="text-align:right">${n2(p)}</td><td style="text-align:right">${sens(p)}</td></tr>`).join("")}</tbody></table>`;
    $("es-lu").textContent = `Chauffer ${n2(P[0])}, ventiler ${n2(P[1])}, pertes ${n2(P[2])}. Coût\u00a0: ${n2(c)}. ` + (c < 12 + 1e-9 ? "Bravo : c’est le minimum, et les trois parts sont égales." : c < 12.05 ? "Vous y êtes presque." : `C’est ${n2(c - 12)} de plus que le minimum.`);
  };
  const poser = P => { R.forEach((r, i) => r.value = P[i]); lire(); };
  $("es-l").addEventListener("input", lire);
  $("es-b").innerHTML = `<button class="bt" type="button" data-b="v">Voir le meilleur réglage</button><button class="bt" type="button" data-b="r">Recommencer</button>`;
  $("es-b").addEventListener("click", ev => { const b = ev.target.closest("button"); if (b) poser(b.dataset.b == "v" ? BON : DEPART); });
  poser(DEPART);
}
