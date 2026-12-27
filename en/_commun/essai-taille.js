/* Essai des nombres entiers, chapitre 8 : donner un dépôt à chaque commune, sans dépasser 14 camions par dépôt. */
{
  const $ = i => document.getElementById(i), F = [10, 8, 9, 12], C = [[3, 9, 5, 2, 2, 8], [4, 10, 8, 8, 8, 10], [2, 10, 6, 12, 3, 4], [8, 6, 2, 2, 11, 1]], Q = [6, 4, 3, 7, 2, 4], U = 14, DEPART = [2, 3, 3, 3, 2, 3], BON = [2, 3, 3, 3, 2, 2];
  $("es-l").innerHTML = `<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(8.2rem,1fr));gap:.6rem;margin:.7rem 0">${Q.map((q, j) => `<label style="display:block">C${j + 1} : ${q} camions<select data-j="${j}" style="display:block;width:100%;font:inherit;padding:.4em .3em;margin-top:.2rem;background:var(--fond);color:var(--texte);border:1px solid var(--texte2)">${F.map((_, i) => `<option value="${i}">D${i + 1}, coût ${C[i][j]}</option>`).join("")}</select></label>`).join("")}</div>`;
  const T = [...$("es-l").querySelectorAll("select")], poser = P => T.forEach((t, j) => t.value = P[j]);
  const lire = () => {
    const a = T.map(t => +t.value), n = F.map((_, i) => a.reduce((s, k, j) => s + (k == i ? Q[j] : 0), 0)), o = n.reduce((s, v, i) => s + (v ? F[i] : 0), 0), l = a.reduce((s, k, j) => s + C[k][j], 0), mal = n.flatMap((v, i) => v > U ? [`D${i + 1}`] : []);
    $("es-t").innerHTML = n.map((v, i) => `<div style="display:flex;align-items:center;gap:.6rem;margin:.3rem 0"><strong style="width:2rem">D${i + 1}</strong><div style="flex:1;max-width:20rem;height:1.1rem;border:1px solid var(--texte2)"><div style="height:100%;width:${Math.min(100, 100 * v / U)}%;background:var(--${v > U ? "erreur" : "domaine"})"></div></div><span>${v ? `${v} sur ${U}` : "fermé"}</span></div>`).join("");
    $("es-lu").textContent = `Ouvrir : ${o}. Livrer : ${l}. Total : ${o + l}. ` + (mal.length ? `${mal.join(" et ")} déborde${mal.length > 1 ? "nt" : ""}.` : o + l == 40 ? "Bravo : c’est le meilleur plan sans partage." : "Ce plan est possible, mais on peut payer moins.");
  };
  $("es-l").addEventListener("change", lire);
  $("es-b").innerHTML = `<button class="bt" type="button" data-b="v">Voir le meilleur plan</button><button class="bt" type="button" data-b="r">Recommencer</button>`;
  $("es-b").addEventListener("click", ev => { const b = ev.target.closest("button"); if (!b) return; poser(b.dataset.b == "v" ? BON : DEPART); lire(); });
  poser(DEPART); lire();
}
