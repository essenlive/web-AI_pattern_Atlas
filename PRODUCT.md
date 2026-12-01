# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

Astro (site statique dans `site/`), publié sur GitHub Pages. Les données vivent hors du site, en YAML dans `motifs/` et `observations/`, validées par `scripts/valider.py`.

## Users

Trois publics à égalité :
- le grand public curieux, qui reçoit des mails, lit des sites et voit des affiches, sans culture technique ;
- les professionnels de la création (designers, rédacteurs, communicants) qui veulent repérer et éviter ces motifs dans leur travail ;
- les formateurs et étudiants, qui s'en servent comme support sur l'IA générative et l'esprit critique.

Situation commune : quelqu'un a un doute sur une production et veut comprendre ce qu'il voit, ou prépare une production et veut éviter le générique.

## Product Purpose

Un référentiel contributif et éducatif des motifs récurrents des productions issues d'IA générative (texte, mail, web, visuel). Chaque motif est décrit, illustré par un exemple reconnaissable, comparé à sa fréquence chez les humains, assorti d'un antidote et sourcé. La communauté vote sur la fiabilité de chaque motif comme indice. Le succès : un lecteur reconnaît un motif au premier coup d'œil, comprend pourquoi il apparaît, et sait qu'un motif isolé ne prouve rien.

## Positioning

Le seul référentiel qui couvre ensemble texte, mail, web et visuel, qui oblige chaque fiche à dire où le motif existait déjà chez les humains (`prevalence_humaine`, `signal`), et qui refuse par construction tout exemple réel identifiable. Ce n'est pas un détecteur.

## Operating Context

- Consultation : on arrive avec un doute ou une curiosité, on parcourt, on filtre par support et par signal, on ouvre une fiche.
- Contribution et vote sur GitHub (issues, pull requests, réactions 👍/👎), selon `CONTRIBUTING.md` et `CHARTE.md`.
- Usage en formation : projection d'une fiche, comparaison exemple / version sans le motif.

## Capabilities and Constraints

- Une page par motif, filtres par support et signal, classement communautaire (borne de Wilson), page À propos.
- Exemples : reconstitués (maquettes réalisées pour l'atlas) ou anonymisés. Jamais de nom, marque, lien ou capture identifiante.
- Langue : français d'abord, anglais prévu ; la structure doit permettre le bilinguisme.
- Vote réservé aux comptes GitHub pour l'instant (limite connue).
- Pas de génération d'images par IA disponible dans l'outillage actuel.

## Brand Commitments

- Nom de travail : Atlas des motifs IA (dépôt `web-AI_pattern_Atlas`).
- Voix : pédagogique, nuancée, jamais accusatrice. Un motif est un indice, pas une preuve.
- Transparence : le site déclare utiliser lui-même des outils d'IA générative.
- Licences : contenu CC BY-SA 4.0, code MIT.

## Evidence on Hand

- 19 motifs d'amorçage dans `motifs/`, tous au statut `propose`, sourcés depuis Wikipedia (Signs of AI writing) et Impeccable (anti-patterns), sauf deux motifs visuels sans source.
- Aucun vote, aucune observation, aucun témoignage : ne rien inventer de tel.

## Product Principles

1. Indice, jamais preuve : chaque motif porte sa prévalence humaine.
2. Reconnaître d'abord : l'exemple vient avant l'explication.
3. Pas de honte : on parle de motifs, jamais de personnes.
4. Ouvert et sourcé : chaque affirmation renvoie à une source ou à un vote.
5. Montrer l'antidote : comprendre sert aussi à mieux produire.

## Accessibility & Inclusion

Public non technique et usage en projection : lisibilité forte, contrastes AA minimum, exemples compréhensibles sans légende technique.
