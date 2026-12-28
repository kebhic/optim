# OPTIM

Bibliothèque de recherche opérationnelle et d'optimisation. Français d'abord, anglais en appui.

Hicham Kebieche, Université Abderrahmane Mira de Béjaïa.

## Construire

Il faut Python 3.11 ou plus récent, sans module à installer, et Quarto.

| Pour | Commande |
|:--|:--|
| contrôler le registre | `python outils/verifier.py` |
| fabriquer le site dans `_site/` | `python outils/construire.py` |
| compiler les PDF et les Beamer d'un volume | `python outils/pdf.py STK` |
| recomposer le livre et le recueil des corrigés | `python outils/manuel.py STK`, ou `INT`, ou `LIN`, ou `PRJ`, ou `GRA`, ou `ENT`, ou `NLN` |
| refaire les figures | `python volumes/STK/figures/figures_01.py` (chapitre 1), `figures.py` (chapitre 2), `figures_03.py` à `figures_10.py` (chapitres 3 à 10) |
| rejouer les calculs | `python volumes/STK/code/controler_01.py` (chapitre 1), `controler.py` (chapitre 2), `controler_03.py` à `controler_10.py` (chapitres 3 à 10) |
| refaire les animations | `manim -qh --fps 30 STK_01_ANI.py Depart`, `STK_02_ANI.py Stock`, `STK_03_ANI.py Remise`, `STK_04_ANI.py Position`, `STK_05_ANI.py Courbe`, `STK_06_ANI.py Cloche`, `STK_07_ANI.py Journal`, `STK_08_ANI.py Suivis`, `STK_09_ANI.py Place`, `STK_10_ANI.py Jat` |

Chaque volume a ses propres dossiers `figures`, `code` et `animation`. Pour l'introduction à la recherche opérationnelle : `python volumes/INT/figures/figures_01.py`, `python volumes/INT/code/controler_01.py` (et `_02`, `_03`, `_04`, `_05`, `_06`, `_07`, `_08`), `manim -qh --fps 30 INT_01_ANI.py Laiterie`, `INT_02_ANI.py Demarche`, `INT_03_ANI.py Equipes`, `INT_04_ANI.py Droite`, `INT_05_ANI.py Hasard`, `INT_06_ANI.py Arrondi`, `INT_07_ANI.py Triche`, `INT_08_ANI.py Moulins`. Pour la programmation linéaire : `python volumes/LIN/figures/figures_01.py`, `python volumes/LIN/code/controler_01.py` (et `_02`, `_03`, `_04`, `_05`, `_06`, `_07`, `_08`, `_09`), `manim -qh --fps 30 LIN_01_ANI.py Conserverie`, `LIN_02_ANI.py Sommets`, `LIN_03_ANI.py Simplexe`, `LIN_04_ANI.py Manque`, `LIN_05_ANI.py Utile`, `LIN_06_ANI.py Offre`, `LIN_07_ANI.py Bornes`, `LIN_08_ANI.py Balayage`, `LIN_09_ANI.py Planning`. Pour la gestion de projet : `python volumes/PRJ/figures/figures_01.py`, `python volumes/PRJ/code/controler_01.py` (et `_02`, `_03`, `_04`, `_05`, `_06`, `_07`, `_08`, `_09`), `manim -qh --fps 30 PRJ_01_ANI.py Reseau`, `PRJ_02_ANI.py Dates`, `PRJ_03_ANI.py Marges`, `PRJ_04_ANI.py Hasard`, `PRJ_05_ANI.py Accelerer`, `PRJ_06_ANI.py Creux`, `PRJ_07_ANI.py Equipe`, `PRJ_08_ANI.py Projets`, `PRJ_09_ANI.py Budget`. Pour les graphes : `python volumes/GRA/figures/figures_01.py`, `python volumes/GRA/code/controler_01.py` (et `_02`, `_03`, `_04`, `_05`, `_06`, `_07`, `_08`), `manim -qh --fps 30 GRA_01_ANI.py Tour`, `GRA_02_ANI.py Tuyaux`, `GRA_03_ANI.py Ambulance`, `GRA_04_ANI.py Eau`, `GRA_05_ANI.py Prix`, `GRA_06_ANI.py Usines`, `GRA_07_ANI.py Affectation`, `GRA_08_ANI.py Couplage`. Pour la programmation en nombres entiers : `python volumes/ENT/figures/figures_01.py`, `python volumes/ENT/code/controler_01.py` (et `_02`, `_03`, `_04`, `_05`, `_06`, `_07`, `_08`, `_09`, `_10`), `manim -qh --fps 30 ENT_01_ANI.py Depots`, `ENT_02_ANI.py Bornes`, `ENT_03_ANI.py Arbre`, `ENT_04_ANI.py Coupes`, `ENT_05_ANI.py Melange`, `ENT_06_ANI.py Tableau`, `ENT_07_ANI.py Quartiers`, `ENT_08_ANI.py Charges`, `ENT_09_ANI.py Lots`, `ENT_10_ANI.py Tangentes`. Pour l'optimisation non linéaire : `python volumes/NLN/figures/figures_01.py`, `python volumes/NLN/code/controler_01.py` (et `_02` à `_10`), `manim -qh --fps 30 NLN_01_ANI.py Creux`, `NLN_02_ANI.py Pas`, `NLN_03_ANI.py Parabole`, `NLN_04_ANI.py Apprendre`, `NLN_05_ANI.py Confiance`, `NLN_06_ANI.py Escalier`, `NLN_07_ANI.py Limite`, `NLN_08_ANI.py Amende`, `NLN_09_ANI.py Chemin`, `NLN_10_ANI.py Tangentes`. Pour l'aide multicritère à la décision : `python volumes/MCD/figures/figures_01.py`, `python volumes/MCD/code/controler_01.py`, `manim -qh --fps 30 MCD_01_ANI.py Dominance`.

Les PDF demandent LuaLaTeX. Chaque document est assemblé dans `_travail/pdf/`, dans un dossier complet qui se compile seul. Les calculs demandent R, et Python avec SciPy. Refaire les figures en PDF demande `rsvg-convert` ; sans lui, les PDF fournis servent.

Une erreur dans le registre arrête la construction.

## Où modifier quoi

| Fichier de `registre/` | Contenu |
|:--|:--|
| `site.toml` | adresse du site, menus, pages équivalentes d'une langue à l'autre |
| `collections.toml` | rayons et collections |
| `volumes.toml` | livres : niveau, prérequis, méthodes, applications, chapitres |
| `ressources.toml` | une fiche par document |
| `sujets.toml` | où trouver chaque sujet |
| `facettes.toml` | valeurs permises et libellés, en français et en anglais |
| `design.toml` | couleurs des modes clair et sombre |
| `parcours.toml`, `glossaire.toml`, `externes.toml` | parcours, termes, volumes des autres bibliothèques |

Les couleurs sont dans `design.toml` ; leurs contrastes sont contrôlés à chaque construction.

`_travail/` et `_site/` sont fabriqués : ne pas les modifier.

## Publier

La branche `main` contient les sources, la branche `gh-pages` contient le site compilé et rien d'autre. `python outils/publier.py "message"` construit le site et l'envoie sur `gh-pages`. Dans les réglages du dépôt, GitHub Pages doit servir la branche `gh-pages`, dossier `/ (root)`. Site : <https://kebhic.github.io/optim/>

## Licences

Textes et figures : CC BY-NC-SA 4.0. Programmes : MIT. Voir [LICENSE.md](LICENSE.md).
