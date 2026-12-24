/* Filtre la liste déjà écrite dans la page : sans JavaScript, la liste complète reste lisible. */
(function () {
  "use strict";
  const $ = i => document.getElementById(i), F = ["collection", "niveau", "type", "lang", "statut", "methode", "application"], L = [...document.querySelectorAll("#docs .doc")];
  const N = s => s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/['\u2019-]/g, " ");
  const U = document.getElementById("docs");
  L.forEach((e, i) => { e.x = N(e.dataset.x); e.t = N(e.querySelector("a").textContent); e.i = i; });
  function rendre(ecrire) {
    const mots = N($("q").value).split(/\s+/).filter(Boolean); let n = 0;
    L.forEach(e => { const ok = mots.every(m => e.x.includes(m)) && F.every(f => !$(f).value || e.dataset[f].split(" ").includes($(f).value)); e.hidden = !ok; n += ok; });
    /* un mot trouvé dans le titre passe avant un mot trouvé ailleurs */
    const s = e => mots.length && mots.every(m => e.t.includes(m)) ? 0 : 1;
    [...L].sort((a, b) => s(a) - s(b) || a.i - b.i).forEach(e => U.append(e));
    $("nb").textContent = n + " " + (n > 1 || (!n && document.documentElement.lang === "en") ? $("nb").dataset.mot : $("nb").dataset.mot.slice(0, -1)); $("vide").hidden = n > 0;
    if (ecrire) { const p = new URLSearchParams(); ["q", ...F].forEach(k => { if ($(k).value) p.set(k === "q" ? "mot" : k, $(k).value); }); history.replaceState(null, "", p.size ? "?" + p : location.pathname); }
  }
  new URLSearchParams(location.search).forEach((v, k) => { if (k === "mot") $("q").value = v; else if (F.includes(k)) $(k).value = v; }); /* « q » est réservé par la recherche de Quarto */
  $("filtres").hidden = false; $("filtres").addEventListener("input", () => rendre(true)); $("filtres").addEventListener("reset", () => setTimeout(() => rendre(true))); rendre(false);
})();
