# Diaporama — Chapitre 3 : Fractales et systèmes itératifs de fonctions

Deux documents pour le cours magistral du chapitre 3 (MAT-2901) :

- `main.tex` : le diaporama projeté (Beamer, 16:9). Il contient les
  énoncés, les figures et des questions dont la réponse apparaît en gris
  après une pause. Son style s'inspire de la classe BeamerJS : fond crème,
  titres en Inter, texte en Charter, boîtes à filet vertical coloré et
  pages de section avec un grand numéro.
- `accompagnement.tex` : le document d'accompagnement de l'enseignant
  (lettre portrait, texte en 13 pt, mise en page aérée). Il contient ce
  qui s'écrit au tableau : démonstrations, calculs détaillés, exemples
  supplémentaires et remarques. Chaque section porte le numéro de la ou
  des diapos auxquelles elle se rapporte (« Diapo 7 », « Diapos 23 et
  24 »).

Dans le diaporama, `\fiche{étiquette}` (par exemple `\fiche{moran}`)
affiche « au tableau » dans le pied de page de la diapo. Cette commande
écrit aussi le numéro de la diapo dans `diapos-fiches.tex`. Dans
`accompagnement.tex`, `\Section{étiquette1,étiquette2}{nature}{titre}`
relit ce fichier pour afficher les bons numéros, et `\voir{étiquette}`
donne un numéro de diapo dans le texte. Si on ajoute ou déplace des
diapos, les numéros se mettent à jour à la compilation suivante.

Ce dossier ne dépend ni de `Livre.tex` ni des fichiers de style du livre,
mais il lit des ressources à la racine du dépôt :

- les figures TikZ générées pour le livre, `../../figures/fractales/*.tikz`
  (courbes, nuages de points, pièces colorées), chargées par
  `\input{figures/fractales/…}` grâce à `\input@path` (défini dans
  `commun.tex`) ;
- l'image `../../figures/python/py-sierpinski.png` ;
- les portraits `helge-von-koch.jpg`, `waclaw-sierpinski.jpg`,
  `karl-weierstrass.jpg` et `benoit-mandelbrot.jpg` de
  `../../figures/portraits/`.

`preambule.tex` est celui des chapitres 1 et 2 (seules différences : un
flocon de von Koch sur la page de titre et des citations sans italique).
`commun.tex` reprend celui du chapitre 2 et ajoute les raccourcis du
chapitre 3 (`\dims`, `\eu`, `\siecle`, `\ap`), les styles des figures
du livre (`fractale`, `nuage`, `courbe`, `piece1` à `piece4`, `trait1` à
`trait4`, `chaosvers`, `chaospas`) et une boîte `algo` pour le
pseudo-code.

Les nuages de points (fougère, arbre, jeu du chaos) sont volumineux : une
compilation de `main.tex` prend quelques minutes.

## Compiler

```
lualatex main.tex            # d'abord : écrit diapos-fiches.tex
lualatex main.tex            # second passage (sommaire, barre de progression)
lualatex accompagnement.tex  # ensuite, deux passages (sommaire)
lualatex accompagnement.tex
```

lualatex est requis, car les documents utilisent fontspec et
unicode-math. Les polices XCharter, Inter et New Computer Modern Math
sont fournies avec TeX Live.

## Structure

```
chapitre3/
├── commun.tex           partagé : polices, siunitx, palette, raccourcis maths,
│                        styles TikZ, boîtes (defn, prop, thm, ex, rem, classe, lumiere…)
├── preambule.tex        thème Beamer : titres, pied de page, pages de section, \fiche, \reponse
├── main.tex             diaporama : page titre, résumé, \input des sections
├── accompagnement.tex   document d'accompagnement, sections repérées par numéro de diapo
├── diapos-fiches.tex    généré par main.tex : étiquette → numéro de diapo
└── sections/
    ├── 00-pourquoi.tex
    ├── 01-koch.tex
    ├── 02-sierpinski.tex
    ├── 03-autosimilarite.tex
    ├── 04-dimension.tex
    ├── 05-sif.tex
    ├── 06-collage.tex
    ├── 07-dim-generalisee.tex
    ├── 08-algorithmes.tex
    ├── 09-monstres-modeles.tex
    └── 10-conclusion.tex
```

## Conventions

- Pas de gras ni d'italique dans le texte courant ; un terme défini est
  écrit en ocre (`\defi{}`).
- Les nombres décimaux s'écrivent avec `\num{}` (virgule décimale), et
  des composantes décimales se séparent par un point-virgule :
  `(2 ; \num{1.4})`.
- Les boîtes ne sont pas numérotées (« Définition. »,
  « Proposition (précision). »), ce qui évite toute désynchronisation
  avec la numérotation du livre.
- Pour ajouter un passage au tableau : mettre `\fiche{nouvelle-étiquette}`
  dans la frame, puis une `\Section{nouvelle-étiquette}{…}{…}` dans
  `accompagnement.tex`, à la place qui suit l'ordre des diapos.
