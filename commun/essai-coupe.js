/* Essai des nombres entiers, chapitre 4 : proposer une coupe a x + b y <= c pour l'atelier. */
{
  const $ = i => document.getElementById(i), DEP = [[1, 3, 8], [2, 4, 11]], n = v => v.toLocaleString("fr", { maximumFractionDigits: 2 }), EPS = 1e-9;
  const P = []; for (let x = 0; x < 6; x++) for (let y = 0; y < 3; y++) if (DEP.every(([a, b, c]) => a * x + b * y <= c)) P.push([x, y]);
  let K, dit;
  const sommets = K => {
    const T = [[-1, 0, 0], [0, -1, 0], ...K], S = [];
    T.forEach(([a, b, c], i) => T.slice(0, i).forEach(([d, e, g]) => { const D = a * e - b * d; if (Math.abs(D) < EPS) return; const x = (c * e - b * g) / D, y = (a * g - c * d) / D; if (T.every(([u, v, w]) => u * x + v * y <= w + EPS) && !S.some(p => Math.hypot(p[0] - x, p[1] - y) < 1e-7)) S.push([x, y]); }));
    const mx = S.reduce((s, p) => s + p[0], 0) / S.length, my = S.reduce((s, p) => s + p[1], 0) / S.length;
    return S.sort((p, q) => Math.atan2(p[1] - my, p[0] - mx) - Math.atan2(q[1] - my, q[0] - mx));
  };
  const mieux = K => sommets(K).reduce((m, p) => 2 * p[0] + 5 * p[1] > 2 * m[0] + 5 * m[1] + EPS ? p : m), entier = p => p.every(v => Math.abs(v - Math.round(v)) < 1e-7);
  const X = x => 20 + 56 * x, Y = y => 190 - 60 * y, nom = ([a, b, c]) => `${a ? (a == 1 ? "" : n(a)) + "x" : ""}${a && b ? " + " : ""}${b ? (b == 1 ? "" : n(b)) + "y" : ""} ≤ ${n(c)}`;
  $("es-t").innerHTML = [["a", 1, "x +"], ["b", 1, "y ≤"], ["c", 3, ""]].map(([i, v, s]) => `<input type="number" id="es-n${i}" min="0" max="20" step="1" value="${v}" aria-label="${i == "a" ? "Nombre devant x" : i == "b" ? "Nombre devant y" : "Nombre à droite"}" style="width:2.6rem;font:inherit;padding:.4em .2em;text-align:center;background:var(--fond);color:var(--texte);border:1px solid var(--texte2)">${s ? `<span>${s}</span>` : ""}`).join("");
  $("es-b").innerHTML = `<button class="bt" type="button" data-b="1">Essayer</button><button class="bt" type="button" data-b="0">Recommencer</button>`;
  const montrer = () => {
    const S = sommets(K), m = mieux(K), f = entier(m);
    $("es-g").innerHTML = `<svg viewBox="0 0 345 215" role="img" aria-label="Domaine de l'atelier ; la meilleure solution est x = ${n(m[0])}, y = ${n(m[1])}" style="width:100%;max-width:30rem"><polygon points="${S.map(p => X(p[0]) + "," + Y(p[1])).join(" ")}" fill="var(--domaine)" fill-opacity=".22" stroke="var(--domaine)" stroke-width="2.5"/>${P.map(p => `<circle cx="${X(p[0])}" cy="${Y(p[1])}" r="4.5" fill="var(--texte)"/>`).join("")}<circle cx="${X(m[0])}" cy="${Y(m[1])}" r="8" fill="var(--${f ? "optimum" : "fond"})" stroke="var(--${f ? "suropt" : "erreur"})" stroke-width="2.5"/>${[0, 1, 2, 3, 4, 5].map(v => `<text x="${X(v)}" y="211" text-anchor="middle" style="font:13px 'IBM Plex Sans',sans-serif;fill:var(--texte2)">${v}</text>`).join("")}</svg>`;
    $("es-lu").textContent = dit + `Solution : x = ${n(m[0])}, y = ${n(m[1])}, gain ${n(2 * m[0] + 5 * m[1])}. ` + (f ? `Elle est entière : c’est le meilleur plan, avec ${K.length - 2} coupe${K.length > 3 ? "s" : ""}.` : "Il reste une fraction.");
  };
  const debut = () => { K = DEP.slice(); dit = ""; montrer(); };
  $("es-b").addEventListener("click", ev => {
    const b = ev.target.closest("button"); if (!b) return; if (b.dataset.b == "0") return debut();
    const C = ["a", "b", "c"].map(i => Math.max(0, +$("es-n" + i).value || 0)), m = mieux(K), perdu = P.find(p => C[0] * p[0] + C[1] * p[1] > C[2] + EPS);
    if (!C[0] && !C[1]) dit = "Mettez un nombre devant x ou devant y. ";
    else if (perdu) dit = `Refusé : ${nom(C)} enlève le plan (${perdu[0]} ; ${perdu[1]}). `;
    else if (C[0] * m[0] + C[1] * m[1] <= C[2] + EPS) dit = `${nom(C)} garde tous les plans, mais n’enlève pas la solution. `;
    else { K.push(C); dit = `Oui, ${nom(C)} est une coupe. `; }
    montrer();
  });
  debut();
}
