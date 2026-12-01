# Atlas des motifs IA

Un référentiel contributif des motifs récurrents que l'on retrouve dans les productions issues d'IA générative : textes, mails, sites web, affiches et visuels.

Chaque motif est décrit, illustré par un exemple reconstitué, comparé à sa fréquence chez les humains, assorti d'un antidote et sourcé. La communauté vote pour dire si un motif est un indice fiable ou non.

## Pourquoi ce site existe

**Le but de ce projet est éducatif.** Il s'agit d'apprendre à reconnaître la place prise par l'IA générative dans ce que nous lisons et voyons tous les jours, et de mieux comprendre comment ces outils façonnent les productions.

**Ce n'est pas un outil pour pointer du doigt les personnes qui utilisent l'IA.** Utiliser l'IA générative n'est ni une faute ni une honte. Ce projet ne publie aucun exemple réel identifiable (ni nom, ni marque, ni lien, ni capture d'une personne ou d'une organisation) et refusera toute contribution qui le ferait. Voir la [charte](CHARTE.md).

**Un motif n'est pas une preuve.** La plupart de ces motifs existaient bien avant l'IA, chez des humains. C'est pour cela que chaque fiche indique sa `prevalence_humaine` et un `signal` (faible, moyen, fort). Repérer un motif isolé ne permet pas de conclure qu'un texte ou un visuel a été produit par une IA.

**Ce projet utilise lui-même des outils d'IA générative.** Le dépôt, le schéma et les premiers motifs ont été préparés avec l'aide d'un assistant IA (Claude, d'Anthropic), puis relus par des humains. Les contributions assistées par IA sont acceptées, à condition d'être relues et signalées (voir [CONTRIBUTING.md](CONTRIBUTING.md)).

Le projet sert à deux choses :

1. **Se former** : comprendre pourquoi les modèles produisent certains motifs et à quelle fréquence on les croise.
2. **Mieux produire** : chaque motif donne un antidote, pour celles et ceux qui utilisent l'IA et veulent un résultat moins générique.

## Organisation

```
motifs/<support>/<id>.yaml      un fichier par motif (texte, mail, web, visuel, video, audio)
observations/<id>.yaml          occurrences anonymes d'un ou plusieurs motifs
schema/                         schémas JSON (motif, observation)
scripts/valider.py              validation (schéma, références, données identifiantes)
scripts/classement.py           calcul du classement à partir des votes
scripts/rendre_exemples.py      rendu des maquettes en images WebP
data/classement.json            classement généré, ne pas éditer à la main
exemples/                       maquettes HTML reconstituées, source des images d'exemple
medias/                         images d'exemple (rendues depuis exemples/, ou anonymisées)
PRODUCT.md, DESIGN.md           contexte produit et système visuel (méthode Impeccable)
```

## Le vote et le classement

Chaque motif validé a une issue GitHub qui sert de bureau de vote (`vote.issue` dans la fiche). On vote avec les réactions :

- 👍 : « je confirme, c'est un vrai indice d'IA générative » ;
- 👎 : « pas un indice fiable, trop répandu chez les humains ».

On vote sur la **fiabilité de l'indice**, pas sur le fait que le motif soit beau ou laid.

Le classement utilise la borne basse de l'intervalle de Wilson : un motif doit réunir assez de votes concordants pour monter, quelques votes ne suffisent pas. Il est recalculé chaque semaine par l'action `classement`.

Deux niveaux coexistent volontairement : le `signal` éditorial, fixé à la relecture et appuyé sur les sources, et le score communautaire issu des votes. Un écart entre les deux est une bonne raison d'ouvrir une discussion.

## Le site

Site statique [Astro](https://astro.build) dans `site/`, qui lit directement `motifs/` et `data/classement.json`.
Publié sur GitHub Pages à chaque push sur `main` et après chaque mise à jour du classement :
https://essenlive.github.io/web-AI_pattern_Atlas/

```bash
cd site && npm install && npm run dev
```

## Les exemples

Chaque motif est illustré par une maquette reconstituée (`exemples/<id>.html`) : une production imaginaire, sans marque ni personne réelles, qui exhibe le motif. Des repères numérotés pointent les indices, et la fiche les légende (`annotations`). Le rendu en image se fait avec :

```bash
pip install playwright && python scripts/rendre_exemples.py [id ...]
```

L'identité visuelle du site a été construite avec [Impeccable](https://impeccable.style) : voir `PRODUCT.md`, `DESIGN.md` et `.impeccable/`.

## Utilisation locale

```bash
pip install -r requirements.txt
python scripts/valider.py
python scripts/classement.py --votes exemple-votes.json      # hors ligne
GITHUB_TOKEN=... python scripts/classement.py essenlive/web-AI_pattern_Atlas
```

## Sources de départ

Les premiers motifs reformulent et citent :

- [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), WikiProject AI Cleanup (CC BY-SA 4.0) ;
- [Impeccable, anti-patterns](https://www.mintlify.com/pbakaus/impeccable/concepts/anti-patterns) et sa [galerie](https://impeccable.style/gallery).

## Licences

- Contenu (motifs, observations, textes) : [CC BY-SA 4.0](LICENSE-CONTENU.md), compatible avec les reprises de Wikipédia.
- Code (scripts, schémas) : [MIT](LICENSE).
