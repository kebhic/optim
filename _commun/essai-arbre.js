/* Essai des nombres entiers, chapitre 3 : faire soi-même la séparation et évaluation, avec la limite faible ou forte. */
{
  const $ = i => document.getElementById(i), F = [10, 8, 9, 12], C = [[3, 9, 5, 2, 2, 8], [4, 10, 8, 8, 8, 10], [2, 10, 6, 12, 3, 4], [8, 6, 2, 2, 11, 1]];
  /* limites fortes calculées par programme linéaire : état des quatre dépôts (? libre, 1 ouvert, 0 fermé), limite, puis part ouverte de chaque dépôt */
  const FORT = Object.fromEntries("???? 36 0.5 0 0.5 0.5;???1 37 0 0 1 1;???0 39 1 0 0 0;??1? 37 0 0 1 1;??11 37 0 0 1 1;??10 43 1 0 1 0;??0? 38 1 0 0 1;??01 38 1 0 0 1;??00 39 1 0 0 0;?1?? 43 0 1 0 1;?1?1 43 0 1 0 1;?1?0 47 1 1 0 0;?11? 45 0 1 1 1;?111 45 0 1 1 1;?110 50 0 1 1 0;?10? 43 0 1 0 1;?101 43 0 1 0 1;?100 47 1 1 0 0;?0?? 36 0.5 0 0.5 0.5;?0?1 37 0 0 1 1;?0?0 39 1 0 0 0;?01? 37 0 0 1 1;?011 37 0 0 1 1;?010 43 1 0 1 0;?00? 38 1 0 0 1;?001 38 1 0 0 1;?000 39 1 0 0 0;1??? 38 1 0 0 1;1??1 38 1 0 0 1;1??0 39 1 0 0 0;1?1? 43 1 0 1 0;1?11 46 1 0 1 1;1?10 43 1 0 1 0;1?0? 38 1 0 0 1;1?01 38 1 0 0 1;1?00 39 1 0 0 0;11?? 46 1 1 0 1;11?1 46 1 1 0 1;11?0 47 1 1 0 0;111? 51 1 1 1 0;1111 54 1 1 1 1;1110 51 1 1 1 0;110? 46 1 1 0 1;1101 46 1 1 0 1;1100 47 1 1 0 0;10?? 38 1 0 0 1;10?1 38 1 0 0 1;10?0 39 1 0 0 0;101? 43 1 0 1 0;1011 46 1 0 1 1;1010 43 1 0 1 0;100? 38 1 0 0 1;1001 38 1 0 0 1;1000 39 1 0 0 0;0??? 37 0 0 1 1;0??1 37 0 0 1 1;0??0 46 0 0 1 0;0?1? 37 0 0 1 1;0?11 37 0 0 1 1;0?10 46 0 0 1 0;0?0? 42 0 0 0 1;0?01 42 0 0 0 1;0?00 56 0 1 0 0;01?? 43 0 1 0 1;01?1 43 0 1 0 1;01?0 50 0 1 1 0;011? 45 0 1 1 1;0111 45 0 1 1 1;0110 50 0 1 1 0;010? 43 0 1 0 1;0101 43 0 1 0 1;0100 56 0 1 0 0;00?? 37 0 0 1 1;00?1 37 0 0 1 1;00?0 46 0 0 1 0;001? 37 0 0 1 1;0011 37 0 0 1 1;0010 46 0 0 1 0;000? 42 0 0 0 1;0001 42 0 0 0 1".split(";").map(x => { const [k, L, ...y] = x.split(" "); return [k, { L: +L, y: y.map(Number) }]; }));
  const faible = e => {
    if (e == "0000") return null;
    const y = [0, 0, 0, 0]; let L = 0;
    C[0].forEach((_, j) => { const p = C.map((l, i) => e[i] == "0" ? 1e9 : l[j] + (e[i] == "?" ? F[i] / 6 : 0)), m = Math.min(...p); L += m; y[p.indexOf(m)] += 1 / 6; });
    F.forEach((f, i) => { if (e[i] == "1") { L += f; y[i] = 1; } });
    return { L, y };
  };
  const nom = e => [...e].map((c, i) => c == "?" ? "" : `D${i + 1} ${c == "1" ? "ouvert" : "fermé"}`).filter(Boolean).join(", ") || "tout est libre";
  const n = x => x.toLocaleString("fr", { maximumFractionDigits: 2 }), entier = v => Math.abs(v - Math.round(v)) < 1e-9;
  let fort = false, U, P, T, cas;
  const suite = () => {
    cas = null;
    while (P.length && !cas) {
      const e = P.pop(), r = fort ? FORT[e] || null : faible(e);
      if (!r) T.push([e, null, "impossible"]);
      else if (Math.ceil(r.L - 1e-6) >= U) T.push([e, r.L, "trop cher"]);
      else if (r.y.every(entier)) { U = Math.round(r.L); T.push([e, r.L, `plan entier, U = ${U}`]); }
      else { cas = { e, r }; T.push([e, r.L, "à couper"]); }
    }
    montrer();
  };
  const montrer = () => {
    $("es-l").innerHTML = ["Limite faible", "Limite forte"].map((s, i) => `<button class="bt" type="button" data-f="${i}" aria-pressed="${fort == !!i}"${fort == !!i ? ' style="background:var(--texte);color:var(--fond)"' : ""}>${s}</button>`).join("");
    $("es-t").innerHTML = `<ol style="margin:.4rem 0;padding-left:1.8rem">${T.map(([e, L, d]) => `<li>${nom(e)} : ${L === null ? "" : `limite ${n(L)}, `}${d}</li>`).join("")}</ol>`;
    $("es-lu").textContent = cas ? `Meilleur plan connu : ${U}. Parts ouvertes : ${cas.r.y.map((v, i) => `D${i + 1} ${n(v)}`).join(" ; ")}. Où couper ?` : `Fini en ${T.length} étapes. Le minimum est ${U}. ` + (T.length > (fort ? 3 : 9) ? `On peut le faire en ${fort ? 3 : 9} étapes.` : "Bravo.");
    $("es-b").innerHTML = (cas ? [...cas.e].map((c, i) => c == "?" ? `<button class="bt" type="button" data-d="${i}">Couper sur D${i + 1}</button>` : "").join("") : "") + `<button class="bt" type="button" data-d="r">Recommencer</button>`;
  };
  const debut = () => { U = 39; P = ["????"]; T = []; suite(); };
  $("es-l").addEventListener("click", ev => { const b = ev.target.closest("button"); if (!b) return; fort = b.dataset.f == "1"; debut(); $("es-l").querySelector(`[data-f="${b.dataset.f}"]`).focus(); });
  $("es-b").addEventListener("click", ev => {
    const b = ev.target.closest("button"); if (!b) return;
    if (b.dataset.d == "r") { debut(); $("es-b").querySelector("button").focus(); return; }
    const i = +b.dataset.d, e = cas.e; T[T.length - 1][2] = `couper sur D${i + 1}`;
    for (const v of ["0", "1"]) P.push(e.slice(0, i) + v + e.slice(i + 1));
    suite(); $("es-b").querySelector("button").focus();
  });
  debut();
}
