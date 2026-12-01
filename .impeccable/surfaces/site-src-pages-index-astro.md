---
version: 1
slug: "site-src-pages-index-astro"
primary_target: "site/src/pages/index.astro"
related_targets: ["site/src/pages/motifs/[id].astro","site/src/pages/classement.astro","site/src/pages/a-propos.astro"]
---

Scope: tout le site (index, fiche motif, classement, à propos). Mode : read.
Audience : grand public, pros de la création, formateurs et étudiants, à égalité. Tâche : reconnaître un motif, comprendre sa fiabilité comme indice, trouver l'antidote.
Contraintes : aucun exemple réel identifiable ; un motif n'est pas une preuve ; FR d'abord, EN prévu ; pas de génération d'images.

## Direction contract

THESIS: chaque motif se lit comme une étiquette de produit normalisée (étiquette énergie, DPE) : une échelle graduée et des rubriques fixes disent en un regard la force de l'indice. Refuse la page éditoriale crème et serif, et la landing tech sombre.
OWN-WORLD: fond blanc froid, encre noire, filets noirs épais, en-têtes de rubrique en capitales condensées (Barlow Condensed), texte courant Atkinson Hyperlegible Next. Une seule rampe orange en trois paliers pour le signal (faible, moyen, fort), jamais vert/rouge moral. Étiquettes de support en pavés noirs, texte blanc.
STORY: le lecteur comprend comment lire l'étiquette, filtre, ouvre une fiche, voit l'exemple annoté, la version sans le motif, la prévalence humaine, l'antidote, puis vote ou contribue.
FIRST VIEWPORT: bandeau noir avec nom et navigation ; titre et chapo à gauche ; à droite le cartouche « Comment lire l'étiquette » avec l'échelle et sa flèche ; dessous la liste filtrable, chaque ligne portant sa mini-échelle. Action principale : ouvrir une fiche. Sur mobile, le cartouche est replié (sa mini-échelle reste visible dans l'en-tête) pour que la première ligne de la liste tienne dans le premier écran.
FORM: étiquette graduée, rang 1 de ma liste, choisie par l'utilisateur à la place du rang 4 tiré. seed:373ce3d270b3f61b (tirage dégradé, sans challengers).
FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance
