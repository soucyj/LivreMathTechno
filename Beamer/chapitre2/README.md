# Diaporama — Chapitre 2 : Espaces métriques

Deux documents pour le cours magistral du chapitre 2 (MAT-2901) :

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

Dans le diaporama, `\fiche{étiquette}` (par exemple `\fiche{taxi}`)
affiche « au tableau » dans le pied de page de la diapo. Cette commande
écrit aussi le numéro de la diapo dans `diapos-fiches.tex`. Dans
`accompagnement.tex`, `\Section{étiquette1,étiquette2}{nature}{titre}`
relit ce fichier pour afficher les bons numéros, et `\voir{étiquette}`
donne un numéro de diapo dans le texte. Si on ajoute ou déplace des
diapos, les numéros se mettent à jour à la compilation suivante.

Ce dossier est autonome : il ne dépend ni de `Livre.tex` ni des
fichiers de style du livre. Les seules ressources externes sont des
images : `../../figures/python/py-sierpinski.png` et les portraits
`felix-hausdorff.jpg` et `stefan-banach.jpg` de `../../figures/portraits/`.
`commun.tex` et `preambule.tex` sont ceux du chapitre 1 ; `commun.tex`
ajoute les raccourcis du chapitre 2 (`\dE`, `\dT`, `\dHam`, `\dH`,
`\boule`, `\Vois`, `\Comp`, `\comp`, `\xb`, `\intoo`, `\intfo`).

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
chapitre1/
├── commun.tex           partagé : polices, siunitx, palette, raccourcis maths,
│                        styles TikZ, boîtes (defn, prop, thm, ex, rem, classe, lumiere…)
├── preambule.tex        thème Beamer : titres, pied de page, pages de section, \fiche, \reponse
├── main.tex             diaporama : page titre, résumé, \input des sections
├── accompagnement.tex   document d'accompagnement, sections repérées par numéro de diapo
├── diapos-fiches.tex    généré par main.tex : étiquette → numéro de diapo
└── sections/
    ├── 00-pourquoi.tex
    ├── 01-distance.tex
    ├── 02-sphere-hamming.tex
    ├── 03-ouverts-fermes.tex
    ├── 04-hausdorff.tex
    ├── 05-completude.tex
    ├── 06-point-fixe.tex
    ├── 07-contractions.tex
    ├── 08-banach.tex
    ├── 09-newton.tex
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
