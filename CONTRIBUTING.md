# Contribuer

Merci de lire la [charte](CHARTE.md) avant tout : pas d'exemple réel identifiable.

## Trois façons de contribuer

### 1. Voter (le plus simple)

Ouvre l'issue de vote d'un motif (lien `vote.issue` dans la fiche) et réagis :
👍 si c'est un indice fiable d'IA générative, 👎 si c'est trop répandu chez les humains pour être un indice. Un commentaire qui explique ton vote est précieux.

### 2. Signaler une observation

Tu as croisé un motif quelque part ? Ouvre une issue avec le modèle **« Signaler une observation »**, ou ajoute un fichier dans `observations/` :

```yaml
id: 2026-12-01-web-landing-saas
motifs: [web-palette-ia, web-grille-cartes-identiques]
date: 2026-12-01
support: web
contexte: page d'accueil d'un outil SaaS de gestion de projet
description: Hero sombre avec dégradé violet, puis six cartes identiques.
extrait: "« Pilotez vos projets. Simplement. Rapidement. Efficacement. »"
contributeur: ton-identifiant-github
```

Le `contexte` décrit un type de production, jamais qui l'a faite.

### 3. Proposer un nouveau motif

1. Vérifie qu'il n'existe pas déjà (cherche dans `motifs/` et dans les issues).
2. Crée `motifs/<support>/<id>.yaml` en suivant le [schéma](schema/motif.schema.json). Inspire-toi d'un motif existant.
3. Mets `statut: propose`.
4. Remplis sérieusement `prevalence_humaine` : c'est le champ qui fait la différence entre un indice et un préjugé.
5. Lance `python scripts/valider.py`.
6. Ouvre une pull request.

## Règles pour les fiches

- **`id`** : `<support>-<mots-cles>` en minuscules, sans accents. Il ne change plus après validation.
- **`signal`** : `fort` seulement si le motif est quasi absent des productions humaines. En cas de doute, `faible` ou `moyen`.
- **`exemples`** : `nature: reconstitue` ou `anonymise`, avec une image (`image`, `alt`) et la légende de ses repères (`annotations`), plus une `version_humaine`. Pour une maquette reconstituée, ajoute `exemples/<id>.html` (inspire-toi des existantes) et lance `python scripts/rendre_exemples.py <id>`. Pour une capture réelle, anonymise tout : visages, noms, logos, adresses, URL.
- **`sources`** : liens publics (articles, guides, études). Un motif sans source reste `propose`.
- **Reprises** : reformule plutôt que copier. Pour un contenu sous CC BY-SA (Wikipédia), cite la source avec sa licence.

## Cycle de vie d'un motif

`propose` → relecture par un maintainer → `valide` (création de l'issue de vote) → éventuellement `conteste` (débat ouvert) ou `obsolete` (les modèles récents ne le produisent plus).

## Contributions assistées par IA

Elles sont acceptées. Coche la case prévue dans la pull request et relis tout : sources réelles, exemples vraisemblables, aucune donnée identifiante.
