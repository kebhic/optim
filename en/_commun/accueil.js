/* L'atelier : max p1 x + p2 y, avec 2x + y <= 100 (machine), x + 3y <= 150 (bois), x <= 45 (commandes). */
{
  const svg = document.getElementById("plan"), $ = i => document.getElementById(i), mots = JSON.parse(svg.dataset.mots);
  const S = [[0, 0], [45, 0], [45, 10], [30, 40], [0, 50]];
  const sommets = h => { const c = [[2, 1, h], [1, 3, 150], [1, 0, 45], [-1, 0, 0], [0, -1, 0]], P = []; c.forEach((a, i) => c.slice(i + 1).forEach(b => { const d = a[0] * b[1] - a[1] * b[0]; if (!d) return; const x = (a[2] * b[1] - a[1] * b[2]) / d, y = (a[0] * b[2] - a[2] * b[0]) / d; if (c.every(k => k[0] * x + k[1] * y <= k[2] + 1e-9)) P.push([x, y]); })); return P; };
  let p = [40, 30], chemin = null, minuterie = 0;
  const val = s => p[0] * s[0] + p[1] * s[1], nb = x => (Math.round(x * 100) / 100).toLocaleString(document.documentElement.lang);
  function dessiner() {
    const W = svg.clientWidth, H = svg.clientHeight, large = matchMedia("(min-width:992px)").matches, bas = 38, g = large ? Math.max(56, (W - 1309) / 2 + 40) : 40;
    const X = x => g + x * (large ? (W * .43 - g) / 50 : (W - g - 20) / 56), Y = y => H - bas - y * (H - bas - (large ? 70 : 46)) / 54, pt = s => X(s[0]) + "," + Y(s[1]);
    const m = Math.max(...S.map(val)), O = S.filter(s => m - val(s) < 1e-9);
    const xm = (W - g) / (X(1) - X(0)) + 2;
    const L = (a, b, c, t) => { /* trace la droite a x + b y = c dans le cadre */ const q = b ? [[-9, (c + 9 * a) / b], [xm, (c - a * xm) / b]] : [[c / a, -9], [c / a, 90]]; return `<line class="${t}" x1="${X(q[0][0])}" y1="${Y(q[0][1])}" x2="${X(q[1][0])}" y2="${Y(q[1][1])}"/>`; };
    const pas = chemin ? chemin.slice(0, chemin.n) : null, ici = pas ? pas.at(-1) : O[0], ang = Math.atan2(Y(0) - Y(1), 3 * (X(1) - X(0))) * 180 / Math.PI;
    const fini = !chemin || chemin.n === chemin.length, w = 7.9 * (nb(ici[0]) + nb(ici[1])).length + 122, ex = X(ici[0]) + 16, ey = Y(ici[1]) - 44;
    let o = `<clipPath id="quart"><rect x="${X(0)}" y="0" width="${W}" height="${Y(0)}"/></clipPath><polygon class="z-dom" points="${S.map(pt).join(" ")}"/>` + `<g clip-path="url(#quart)">` + L(2, 1, 100, "z-con") + L(1, 3, 150, "z-con") + L(1, 0, 45, "z-con") + L(p[0], p[1], val(ici), "z-obj") + "</g>";
    o += `<line class="z-axe" x1="0" y1="${Y(0)}" x2="${W}" y2="${Y(0)}"/><line class="z-axe" x1="${X(0)}" y1="0" x2="${X(0)}" y2="${H}"/>`;
    o += `<text class="t-dom" x="${X(4)}" y="${Y(large ? 22 : 24)}">${mots.domaine}</text>`;
    if (large) { const bx = X(118) < W - 60 ? 92 : 74; o += `<text transform="translate(${X(bx)},${Y((150 - bx) / 3) - 9}) rotate(${ang})">${mots.bois}</text>`; }
    o += `<text x="${X(0) + 8}" y="${large ? 24 : 18}">${mots.y}</text><text x="${W - 12}" y="${H - 12}" text-anchor="end">${mots.x}</text>`;
    [10, 20, 30, 40, 50].forEach(v => { o += `<text x="${X(v)}" y="${H - 14}" text-anchor="middle">${v > 40 && !large ? "" : v}</text><text x="${X(0) - 8}" y="${Y(v) + 5}" text-anchor="end">${v}</text>`; });
    if (O.length > 1 && fini) o += `<line class="z-bord" x1="${X(O[0][0])}" y1="${Y(O[0][1])}" x2="${X(O[1][0])}" y2="${Y(O[1][1])}"/>`;
    if (pas) o += `<polyline class="z-chemin" points="${pas.map(pt).join(" ")}"/>`;
    S.forEach(s => { o += `<circle class="z-som" cx="${X(s[0])}" cy="${Y(s[1])}" r="4"/>`; });
    if (fini) o += `<rect class="z-etiq" x="${ex}" y="${ey}" width="${w}" height="30"/><text class="t-opt" x="${ex + 10}" y="${ey + 21}">${mots.opt} (${nb(ici[0])} ; ${nb(ici[1])})</text><circle class="z-opt" cx="${X(ici[0])}" cy="${Y(ici[1])}" r="9"/>`;
    else o += `<circle class="z-som" cx="${X(ici[0])}" cy="${Y(ici[1])}" r="9"/>`;
    svg.innerHTML = o;
    $("v1").textContent = p[0]; $("v2").textContent = p[1];
    const gain = Math.max(...sommets(101).map(val)) - m;
    $("lecture").textContent = !fini ? mots.etape.replace("{n}", chemin.n - 1).replace("{v}", nb(val(ici))) : (O.length > 1 ? mots.bord : mots.plan.replace("{x}", nb(ici[0])).replace("{y}", nb(ici[1]))) + " " + mots.gain.replace("{v}", nb(m)) + " " + mots.prix.replace("{v}", nb(gain));
  }
  const regler = () => { clearTimeout(minuterie); chemin = null; $("simplexe").disabled = false; p = [+$("p1").value, +$("p2").value]; dessiner(); };
  $("p1").addEventListener("input", regler); $("p2").addEventListener("input", regler);
  $("simplexe").addEventListener("click", () => { /* de sommet en sommet, tant que la marge augmente */
    const n = S.length, d = p[0] >= p[1] ? 1 : -1, c = [S[0]]; let i = 0;
    while (val(S[(i + d + n) % n]) > val(S[i]) + 1e-9) { i = (i + d + n) % n; c.push(S[i]); }
    c.n = 1; chemin = c; $("simplexe").disabled = true; dessiner();
    const avance = () => { c.n++; dessiner(); if (c.n < c.length) minuterie = setTimeout(avance, 900); else $("simplexe").disabled = false; };
    minuterie = setTimeout(avance, 700);
  });
  const ro = new ResizeObserver(dessiner); ro.observe(svg);
  document.querySelectorAll(".vide-js").forEach(e => { e.hidden = false; });
}
