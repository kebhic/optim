"""Page « Identité visuelle » : tous les composants, sur l'exemple de la quantité économique de commande."""
from design import *
def courbe():
    X = lambda q: 60 + q * 1.3; Y = lambda c: 300 - c * .24
    qs = range(60, 451, 5); D_, K_, h_ = 1200, 50, 3
    f = lambda g: " ".join(f"{X(q):.1f},{Y(g(q)):.1f}" for q in qs)
    cd = lambda q: D_ * K_ / q; g = lambda q: q * h_ / 2; tot = lambda q: cd(q) + g(q)
    axes = "".join(f'<text x="{X(q)}" y="322" text-anchor="middle">{q}</text>' for q in (100, 200, 300, 400)) + "".join(f'<text x="52" y="{Y(c) + 5}" text-anchor="end">{c}</text>' for c in (300, 600, 900))
    return f'''<figure><svg class="fig" viewBox="0 0 760 345" role="img" aria-label="Le coût total est minimal pour une commande de 200 unités"><line class="z-axe" x1="60" y1="300" x2="700" y2="300"/><line class="z-axe" x1="60" y1="20" x2="60" y2="300"/>{axes}
<polyline fill="none" stroke="var(--texte2)" stroke-width="1.5" stroke-dasharray="6 5" points="{f(cd)}"/><polyline fill="none" stroke="var(--texte2)" stroke-width="1.5" points="{f(g)}"/><polyline fill="none" stroke="var(--domaine)" stroke-width="3.5" points="{f(tot)}"/>
<text x="652" y="{Y(tot(450)) + 5}">coût total</text><text x="652" y="{Y(g(450)) + 12}">garde</text><text x="652" y="{Y(cd(450)) + 5}">commandes</text>
<line class="z-obj" x1="{X(200)}" y1="{Y(600)}" x2="{X(200)}" y2="300"/><rect class="z-etiq" x="{X(200) - 62}" y="{Y(600) - 44}" width="124" height="28"/><text x="{X(200)}" y="{Y(600) - 25}" text-anchor="middle" style="font-weight:600;fill:var(--suropt)">200 unités, 600</text><circle class="z-opt" cx="{X(200)}" cy="{Y(600)}" r="8"/>
<text x="700" y="342" text-anchor="end">taille d'une commande, Q</text></svg><figcaption>Coût annuel selon la taille des commandes. Les données sont fictives.</figcaption></figure>'''
def corps():
    H = lambda s: "```{=html}\n" + s + "\n```\n"
    nu = "".join(f'<li><b style="background:var(--{k})"></b>{h(v["role"])}<span>clair {v["clair"]}<br>sombre {v["sombre"]}</span></li>' for k, v in K.items())
    ct = "\n".join(f"| {K[a]['role']} sur {K[b]['role'][0].lower() + K[b]['role'][1:]} | {rapport(a, b, 'clair'):.1f} | {rapport(a, b, 'sombre'):.1f} | {s} |".replace(".", ",") for a, b, s in D["controle"]["paires"][:10])
    sts = "".join(f'<span class="st st-{s}">{x["fr"]}</span>' for s, x in F["statuts"].items())
    ray = "".join(f'<span class="r-{k}" style="color:var(--r);display:inline-flex;gap:.5rem;align-items:center">{pic(k)}{h(r["fr"])}</span>' for k, r in RAY.items())
    return f'''## Couleurs

La sarcelle désigne ce qui est réalisable. Le jaune désigne l'optimum, et rien d'autre.

{H(f'<ul class="nuancier">{nu}</ul>')}

| Texte et fond | Mode clair | Mode sombre | Minimum |
|:--|--:|--:|--:|
{ct}

: Contrastes mesurés à chaque construction

## Lettres

Les titres et l'interface sont en IBM Plex Sans. Les chapitres se lisent en IBM Plex Serif, le code en IBM Plex Mono et les formules en STIX Two Math. Toutes ces polices sont libres et hébergées sur le site.

## Pictogrammes et statuts

{H(f'<div class="demo">{ray}</div><div class="demo">{sts}</div>')}

Un statut se reconnaît à sa forme et à son mot, jamais à sa seule couleur.

## Boutons et champs

{H('<div class="demo"><button class="bt bt-1" type="button">Lire le livre</button><button class="bt" type="button">Télécharger le PDF</button><button class="bt" type="button" disabled>Pas encore paru</button></div><form class="cherche" onsubmit="return false"><input class="champ" id="demo-q" type="search" aria-label="Exemple de champ" placeholder="point de commande"><button class="bt bt-1">Chercher</button></form>')}

## Une page de chapitre

L'étiquette d'un énoncé est dans la marge. Le texte se lit ainsi sans interruption, et chaque énoncé se repère d'un coup d'œil. Les nombres sont fictifs.

::: {{.enonce .definition}}
Définition *Coût annuel*

Une entreprise vend $D$ unités par an. Une commande coûte $K$, quelle que soit sa taille. Garder une unité un an coûte $h$. Si chaque commande contient $Q$ unités, le coût annuel est
$$C(Q)=\\frac{{D}}{{Q}}\\,K+\\frac{{Q}}{{2}}\\,h,\\qquad Q>0.$$
:::

::: {{.enonce .theoreme}}
Théorème *Quantité économique de commande*

La fonction $C$ a un minimum unique, atteint en
$$Q^{{*}}=\\sqrt{{\\frac{{2KD}}{{h}}}},\\qquad\\text{{et}}\\qquad C(Q^{{*}})=\\sqrt{{2KDh}}.$$
:::

::: {{.enonce .preuve}}
Démonstration

Pour tout $Q>0$, on développe le carré :
$$C(Q)-\\sqrt{{2KDh}}=\\left(\\sqrt{{\\frac{{DK}}{{Q}}}}-\\sqrt{{\\frac{{Qh}}{{2}}}}\\right)^{{2}}\\ge 0.$$

L'égalité a lieu si et seulement si $DK/Q=Qh/2$, c'est-à-dire $Q^{{2}}=2KD/h$.
:::

::: {{.enonce .exemple}}
Exemple *Calcul à la main*

Avec $D=1200$, $K=50$ et $h=3$, on trouve $Q^{{*}}=\\sqrt{{40\\,000}}=200$. L'entreprise passe donc six commandes par an.

```{{=html}}
<div class="tab"><table class="table"><thead><tr><th>Q</th><th>Commandes</th><th>Garde</th><th>Coût total</th></tr></thead><tbody><tr><td>100</td><td>600</td><td>150</td><td>750</td></tr><tr><td>150</td><td>400</td><td>225</td><td>625</td></tr><tr class="optimum"><td>200</td><td>300</td><td>300</td><td>600</td></tr><tr><td>300</td><td>200</td><td>450</td><td>650</td></tr><tr><td>400</td><td>150</td><td>600</td><td>750</td></tr></tbody></table></div>
```
:::

{H(courbe())}

::: {{.enonce .attention}}
Attention

La demande est supposée constante et connue. Avec une demande variable, il faut un stock de sécurité.
:::

### Vérifier par le calcul

```python
from math import sqrt
D, K, h = 1200, 50, 3
Q = sqrt(2 * K * D / h)
print(Q, D / Q * K + Q / 2 * h)
```

{H('<div class="sortie">200.0 600.0</div>')}

::: {{.enonce .exercice}}
Exercice 1 *Facile*

La demande quadruple. Par combien la taille des commandes est-elle multipliée ?

```{{=html}}
<details class="corrige"><summary>Voir la solution</summary><p>Q* dépend de la racine carrée de D. Elle est donc multipliée par 2.</p></details>
```
:::

{H('<nav class="suite" aria-label="Chapitres voisins"><div><span>Chapitre précédent</span><a href="../volumes/stk.html">Pourquoi garder un stock ?</a></div><div><span>Chapitre suivant</span><a href="../volumes/stk.html">Remises, ruptures, livraison progressive</a></div></nav>')}
'''
