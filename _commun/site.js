/* Place le sélecteur de langue dans la barre, et rend au clavier les zones qui défilent. */
document.addEventListener("DOMContentLoaded", () => {
  const l = document.querySelector("main .langues"), s = document.getElementById("quarto-search");
  if (l && s) s.before(l);
  document.querySelectorAll("math[display=block], .tab, .sortie, pre").forEach(e => { if (e.scrollWidth > e.clientWidth + 1) e.tabIndex = 0; });
});
