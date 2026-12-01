---
name: Atlas des motifs IA
description: Chaque motif se lit comme une étiquette normalisée, avec une échelle graduée du signal.
colors:
  encre: "#111111"
  blanc: "#ffffff"
  texte-secondaire: "#3a3a3a"
  gris-clair: "#dcdcdc"
  gris-fond: "#f2f2f0"
  signal-faible: "#ffc078"
  signal-moyen: "#fd7e14"
  signal-fort: "#e8590c"
  signal-faible-pale: "#fff1df"
  signal-moyen-pale: "#ffe3c8"
  signal-fort-pale: "#fdd5bf"
typography:
  display:
    fontFamily: "Barlow Condensed, Arial Narrow, sans-serif"
    fontSize: "clamp(2.4rem, 5vw, 3.9rem)"
    fontWeight: 800
    lineHeight: 1.02
    letterSpacing: "-0.005em"
  headline:
    fontFamily: "Barlow Condensed, Arial Narrow, sans-serif"
    fontSize: "1.65rem"
    fontWeight: 800
    lineHeight: 1.02
  label:
    fontFamily: "Barlow Condensed, Arial Narrow, sans-serif"
    fontSize: "1rem"
    fontWeight: 700
    lineHeight: 1
    letterSpacing: "0.05em"
  body:
    fontFamily: "Atkinson Hyperlegible Next Variable, system-ui, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 400
    lineHeight: 1.6
  data:
    fontFamily: "ui-monospace, SF Mono, Menlo, Consolas, monospace"
    fontSize: "0.85em"
rounded:
  none: "0"
  repere: "50%"
spacing:
  xs: "0.3rem"
  sm: "0.6rem"
  md: "1.1rem"
  lg: "1.75rem"
  xl: "2.75rem"
components:
  bandeau:
    backgroundColor: "{colors.encre}"
    textColor: "{colors.blanc}"
    padding: "0.85rem 1.5rem"
  bouton-contribuer:
    backgroundColor: "{colors.signal-fort}"
    textColor: "{colors.encre}"
    typography: "{typography.label}"
    rounded: "{rounded.none}"
    padding: "0.35rem 0.6rem"
  bouton-contribuer-hover:
    backgroundColor: "{colors.signal-faible}"
  pave-support:
    backgroundColor: "{colors.encre}"
    textColor: "{colors.blanc}"
    typography: "{typography.label}"
    rounded: "{rounded.none}"
    padding: "0.3rem 0.45rem 0.25rem"
  filtre-actif:
    backgroundColor: "{colors.encre}"
    textColor: "{colors.blanc}"
    typography: "{typography.label}"
    padding: "0.4rem 0.7rem 0.35rem"
  repere-numerote:
    backgroundColor: "{colors.signal-fort}"
    textColor: "{colors.blanc}"
    rounded: "{rounded.repere}"
    size: "2rem"
---

# Design System: Atlas des motifs IA

## Overview

L'atlas emprunte son monde à l'étiquetage normalisé que tout le monde connaît en France : étiquette énergie, diagnostic de performance énergétique. Chaque motif est une fiche à rubriques fixes, encadrée de filets noirs épais, avec une échelle graduée qui dit en un regard la force de l'indice. Le cadre porte l'identité (bandeau, cartouche, filets, capitales condensées) ; la colonne de lecture reste calme, en blanc, dans une police très lisible.

Le site est en mode lecture : la question du lecteur passe avant tout. Il refuse deux looks par défaut : la page éditoriale crème et serif, et la landing tech sombre à halo violet (que l'atlas recense comme motif).

## Colors

Stratégie restreinte : neutres froids (blanc pur, encre noire) et une seule rampe orange en trois paliers, réservée au signal.

- **Encre** `#111111` : texte, filets, bandeau, pavés de support, curseur de l'échelle.
- **Blanc** `#ffffff` : fond de page et de fiche. Jamais de crème.
- **Gris fond** `#f2f2f0` : survol des lignes, rubrique Antidote, fond des planches.
- **Rampe du signal** : faible `#ffc078`, moyen `#fd7e14`, fort `#e8590c`. Elle mesure la force d'un indice, pas un bien ou un mal : pas de vert ni de rouge. Les paliers inactifs prennent la version pâle de leur propre teinte, avec un texte sombre.
- **Repères** sur les images d'exemple : cercle `#e8590c`, chiffre blanc, contour encre.

## Typography

- **Barlow Condensed** (700, 800) pour tout ce qui relève de l'étiquette : titres en capitales, intitulés de rubrique, pavés, navigation, échelle.
- **Atkinson Hyperlegible Next** pour le texte courant : public non technique et usage en projection.
- **Monospace** uniquement pour les identifiants de motifs (données).
- Mesure : 38 rem au plus pour les paragraphes longs, 31 rem dans le pied de page.

## Layout

Largeur maximale de 74 rem. Accueil : titre et chapo à gauche, cartouche « Comment lire l'étiquette » à droite, puis la liste filtrable sous un filet de 6 px. Fiche : cadre de 5 px, en-tête à deux colonnes (titre, cartouche Signal), bande de données en cellules, exemple pleine largeur, comparaison avec et sans le motif, trois rubriques côte à côte, annexe. Points de rupture à 60 rem (cartouche sous le titre), 56 rem (fiche sur une colonne) et 42 rem et 40 rem (mobile : cartouche replié avec mini-échelle, images d'exemple défilantes à 46 rem).

## Elevation & Depth

Plat, comme un imprimé. Aucune ombre dans l'interface : la hiérarchie vient des filets (2 px, 3 px, 5 px, 6 px) et des aplats noirs. Seuls les repères numérotés posés sur les images d'exemple portent une ombre douce, pour se détacher de la maquette.

## Shapes

Angles droits partout. Deux exceptions : les flèches de l'échelle (pointe à droite, comme sur une étiquette énergie) et les repères numérotés, ronds.

## Components

- **Échelle graduée** (`Signal`, grande) : trois flèches de longueur croissante, le palier du motif en couleur pleine suivi d'un curseur noir qui répète son nom.
- **Mini-échelle** (`Signal`, petite) : trois barres de hauteur croissante, seul le palier du motif est coloré et cerclé d'encre, suivi du mot.
- **Cartouche** : bloc encadré dont l'en-tête est une bande noire en capitales.
- **Pavé de support** : bloc noir, texte blanc en capitales condensées.
- **Filtres** : groupes de boutons radio en cellules encadrées, la cellule choisie en noir.
- **Repères numérotés** : cercles orange sur l'image, légende numérotée identique sous l'image.
- **Avec et sans le motif** : deux panneaux encadrés, le premier teinté orange pâle.

## Do's and Don'ts

- Faire : garder le cadre (filets noirs, capitales condensées, échelle) et laisser la colonne de lecture calme.
- Faire : réserver l'orange au signal et aux repères.
- Faire : présenter chaque exemple comme reconstitué ou anonymisé.
- Ne pas faire : de crème, de serif décoratif, de dégradé, de verre dépoli, de halo, de bordure sur un seul côté, de grille de cartes à icônes.
- Ne pas faire : d'échelle vert vers rouge, qui donnerait une lecture morale du signal.
- Ne pas faire : d'ombre dans l'interface.
