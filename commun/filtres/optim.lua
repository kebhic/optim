-- Énoncés, figures, renvois et typographie française. La même source donne le site (HTML) et le PDF (LaTeX).
--   ::: {#th-qec .theoreme titre="Quantité économique"}  ...  :::      numéroté, avec étiquette en marge
--   ![Légende.](../figures/dents.svg){#dents}                          SVG incorporé en HTML, PDF en LaTeX
--   [](#th-qec)                                                        devient « théorème 2.3 »
local NOM = {definition="Définition", theoreme="Théorème", proposition="Proposition", corollaire="Corollaire", lemme="Lemme", exemple="Exemple", exercice="Exercice", reponse="Exercice", preuve="Démonstration", attention="Attention", remarque="Remarque", reperes="Repères", retenir="À retenir", objectifs="Objectifs", methode="Méthode"}
local COMPTE = {definition="e", theoreme="e", proposition="e", corollaire="e", lemme="e", exemple="e", exercice="x", reponse="x"}
local TRAIT = {theoreme={"3","domaine"}, proposition={"3","domaine"}, corollaire={"3","domaine"}, lemme={"3","domaine"}, attention={"3","erreur"}, retenir={"3","texte"}, objectifs={"3","texte"}, exemple={".6","filet"}, exercice={".6","filet"}, reponse={".6","filet"}, preuve={".6","bord"}, remarque={".6","filet"}}
local n, ref, ch = {e=0, x=0, f=0}, {}, ""
local tex = function() return quarto.doc.is_format("latex") end
local function genre(d) for _, c in ipairs(d.classes) do if NOM[c] then return c end end end
local R = function(s) return pandoc.RawBlock("latex", s) end

-- Dans un livre, un bloc vide {.debut numero="3"} ouvre le chapitre 3 et remet les compteurs à zéro.
local function debut(d) ch = d.attributes.numero .. "."; n = {e=0, x=0, f=0} end
local function numeroter(doc)
  ch = doc.meta.chapitre and pandoc.utils.stringify(doc.meta.chapitre) .. "." or ""
  doc:walk{ traverse = "topdown",
    Div = function(d) if d.classes:includes("debut") then debut(d) end; local g = genre(d)
      if g and COMPTE[g] then local k = COMPTE[g]; n[k] = n[k] + 1; local id = d.identifier ~= "" and d.identifier or (g .. n[k]); ref[id] = {NOM[g], ch .. n[k]} end end,
    Figure = function(f) n.f = n.f + 1; ref[f.identifier ~= "" and f.identifier or f.content[1].content[1].identifier] = {"Figure", ch .. n.f} end }
  n = {e=0, x=0, f=0}
end

local function enonce(d)
  local g = genre(d); if not g then return end
  local lab, tit = NOM[g], d.attributes.titre
  if COMPTE[g] then local k = COMPTE[g]; n[k] = n[k] + 1; lab = lab .. " " .. ch .. n[k] end
  d.attributes.titre = nil
  if tex() then
    local t = TRAIT[g] or {"1", "texte"}
    local avant = "" -- un énoncé et son tableau restent sur la même page
    if g == "exercice" and d.content[2] and d.content[2].t == "Table" then avant = "\\needspace{" .. (#d.content[2].bodies[1].body * 7 + 72) .. "mm}" end
    local o = pandoc.List{R(avant .. string.format("\\begin{enonce}{%s}{%s}{%s}{%s}%s", t[1], t[2], lab, (tit or ""):gsub(" %%", "\u{a0}\\%%") .. "", d.identifier ~= "" and "\\hypertarget{" .. d.identifier .. "}{}" or ""))}
    if g == "preuve" then local z = d.content[#d.content]; if z.t == "Para" then z.content:insert(pandoc.RawInline("latex", "\\finpreuve{}")) end end
    o:extend(d.content); o:insert(R("\\end{enonce}")); return o
  end
  local p = pandoc.List{pandoc.Str(lab)}; if tit then p:extend{pandoc.Space(), pandoc.Emph{pandoc.Str(tit)}} end
  d.content:insert(1, pandoc.Para(p)); d.classes:insert("enonce"); return d
end

local function figure(f)
  local im; f:walk{Image = function(i) im = i end}; if not im then return end
  n.f = n.f + 1; local id = f.identifier ~= "" and f.identifier or im.identifier
  local leg = pandoc.List{pandoc.Strong{pandoc.Str("Figure\u{a0}" .. ch .. n.f .. ".")}, pandoc.Space()}; leg:extend(pandoc.utils.blocks_to_inlines(f.caption.long))
  if tex() then
    local p = im.src:gsub("figures/([%w-]+)%.svg", "figures/pdf/%1-clair.pdf")
    return {R("\\begin{optimfigure}" .. "\\hypertarget{" .. id .. "}{}\\includegraphics[width=\\linewidth]{" .. p .. "}\\par\\legende{"), pandoc.Plain(leg), R("}\\end{optimfigure}")}
  end
  local h = assert(io.open(im.src, "r"), "figure absente : " .. im.src); local s = h:read("a"); h:close()
  return {pandoc.RawBlock("html", '<figure id="' .. id .. '">' .. s .. "<figcaption>"), pandoc.Plain(leg), pandoc.RawBlock("html", "</figcaption></figure>")}
end

local function lien(a)
  if #a.content == 0 and a.target:sub(1, 1) == "#" then
    local r = assert(ref[a.target:sub(2)], "renvoi inconnu : " .. a.target); local s = (r[1]:lower():gsub("É", "é")) .. "\u{a0}" .. r[2]
    if tex() then return pandoc.RawInline("latex", "\\hyperlink{" .. a.target:sub(2) .. "}{" .. s .. "}") end
    a.content = {pandoc.Str(s)}; return a
  end
end

local function insecable(l)
  for i = #l - 1, 2, -1 do
    if l[i].t == "Space" and l[i - 1].t == "Str" and l[i + 1].t == "Str" and l[i - 1].text:match("%d$") and (l[i + 1].text:match("^%d%d%d") or l[i + 1].text:match("^%%") or l[i + 1].text:match("^DA")) then l[i] = pandoc.Str("\u{a0}") end
    if l[i].t == "Space" and l[i + 1].t == "Str" and l[i + 1].text:match("^[?!;:]") or l[i].t == "Space" and l[i + 1].t == "Str" and l[i + 1].text:match("^»") then l[i] = pandoc.Str("\u{a0}")
    elseif l[i].t == "Space" and l[i - 1].t == "Str" and l[i - 1].text:match("«$") then l[i] = pandoc.Str("\u{a0}") end
  end
  if l[2] and l[1].t == "Str" and l[1].text == "«" and l[2].t == "Space" then l[2] = pandoc.Str("\u{a0}") end
  return l
end

local function span(s)
  if tex() and s.classes:includes("optimum") then local o = pandoc.List{pandoc.RawInline("latex", "\\optimum{")}; o:extend(s.content); o:insert(pandoc.RawInline("latex", "}")); return o end
end
local function tableau(t)
  if not tex() then return end
  local n = 2; for _, b in ipairs(t.bodies) do n = n + #b.body end
  return {R("\\needspace{" .. (n * 7 + 6) .. "mm}"), t}
end
local function div(d)
  if d.classes:includes("debut") then debut(d); return {} end
  if d.classes:includes("sortie") and tex() then return {R("\\begin{sortie}\\mbox{}"), R((d.content[1].text:gsub("[%%&#_${}]", "\\%0"):gsub(" ", "~"):gsub("\n", "\\\\\n\\mbox{}"))), R("\\end{sortie}")} end
  if d.classes:includes("sortie") then return pandoc.RawBlock("html", '<pre class="sortie">' .. d.content[1].text:gsub("&", "&amp;"):gsub("<", "&lt;") .. "</pre>") end
  return enonce(d)
end
return {{Pandoc = function(doc)
  numeroter(doc)
  if tex() then -- un titre ne reste jamais seul au-dessus d'un tableau repoussé à la page suivante
    local b = pandoc.List{}
    for i, x in ipairs(doc.blocks) do local y = doc.blocks[i + 1]
      local z, w = doc.blocks[i + 2], doc.blocks[i + 3] -- deux titres qui se suivent, puis un énoncé
      if x.t == "Header" and y and y.t == "Para" and z and z.t == "CodeBlock" then b:insert(R("\\needspace{70mm}")) end
      if x.t == "Header" and y and y.t == "Header" and z and z.t == "Para" and w and w.t == "CodeBlock" then b:insert(R("\\needspace{115mm}")) end
      if x.t == "Header" and y and y.t == "Para" and z and z.t == "Header" and w and w.t == "Para" and doc.blocks[i + 4] and doc.blocks[i + 4].t == "CodeBlock" then b:insert(R("\\needspace{122mm}")) end
      if x.t == "Header" and y and y.t == "Header" and z and z.t == "Div" and genre(z) then b:insert(R("\\needspace{80mm}")) end
      if x.t == "Header" and y and y.t == "Para" and z and z.t == "Table" then b:insert(R("\\needspace{" .. (#z.bodies[1].body * 8 + 45) .. "mm}")) end
      if x.t == "Header" and y and y.t == "Div" then
        if y.content[1] and y.content[1].t == "Table" then y = y.content[1] elseif genre(y) then local u = y.content[2]; b:insert(R("\\needspace{" .. (u and u.t == "Table" and #u.bodies[1].body * 7 + 92 or 65) .. "mm}")) end end
      if x.t == "Header" and y and y.t == "Table" then b:insert(R("\\needspace{" .. (#y.bodies[1].body * 9 + 30) .. "mm}")) end; b:insert(x) end
    doc.blocks = b
  end
  if not FORMAT:match("latex") then -- à l'écran, la virgule décimale reste collée au nombre
    doc = doc:walk({Math = function(m)
      m.text = m.text:gsub("\\mathbf{(%d+){,}(%d+)}", "\\textbf{%1,%2}"):gsub("(%d+){,}(%d+)", "\\text{%1,%2}"); return m end})
  end
  return doc:walk({traverse = "topdown", Div = div, Figure = figure}):walk({Table = tableau}):walk({Link = lien, Span = span, Inlines = insecable})
end}}
