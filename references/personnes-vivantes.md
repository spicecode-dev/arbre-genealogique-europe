# Les personnes vivantes : c'est vous qui décidez

Un arbre commence par des gens en vie. Leurs informations sont utiles : sans elles, on ne peut ni prouver les liens proches, ni réunir les cousins. L'IA peut donc les demander et les noter **dans l'arbre privé**. Mais elle ne décide jamais seule de ce qu'elle en fait.

## Quand l'IA demande votre accord

| Moment | Ce qu'elle demande |
| --- | --- |
| Au début | « Que voulez-vous noter sur les vivants : tout ce qui aide, seulement les noms, ou rien ? » |
| Avant de chercher quelqu'un en ligne | « Je peux chercher [nom] ? Voici pourquoi et sur quels sites. » |
| Avant d'envoyer à une autre IA | « Ce texte contient des infos sur [noms]. Je l'envoie tel quel, je les retire, ou je n'envoie pas ? » |
| Avant de créer une page ou un fichier | « Qui va le voir ? On affiche les vivants, seulement leur nom, ou on les masque ? » |
| Avant de mettre en ligne | « Voici les vivants qui seront visibles : [liste]. D'accord pour chacun ? » |

Un accord vaut pour ce qui a été montré. Un nouvel envoi ou un nouveau public, c'est une nouvelle question.

## Sans réponse

L'IA prend le choix le plus prudent : elle garde l'information dans l'arbre privé et la masque dans ce qui sort. Elle le dit, et continue.

## À penser avant de dire oui

- La personne concernée est-elle au courant ? Pour une page que d'autres verront, demandez-lui. En Europe, chacun peut demander de ne pas y figurer.
- Pour un enfant, l'accord vient de ses parents.
- Une date de naissance complète avec un lieu et le nom de la mère peut servir à une fraude. Sur une page partagée, l'année suffit souvent.

## Ce que l'IA ne demande jamais

Numéro national, mot de passe, numéro de carte ou de compte. L'arbre n'en a pas besoin.

Et dans le projet public sur GitHub : aucune donnée de votre famille, vivante ou non.

## Avec les outils

`"vivant": true` masque la personne dans les fichiers produits. **Un oubli est rattrapé** : une personne sans décès noté, qui a pu naître il y a moins de 110 ans, est masquée aussi. Pour voir la liste, et pourquoi :

```bash
python3 scripts/vivants.py ma-famille.local.json
```

Elle est décédée ? Notez le décès, ou `"vivant": false` si la date est inconnue. Attention : la note d'une personne décédée peut nommer un vivant, et aucun outil ne le voit. Relisez avant de partager.

Pour tout afficher, après votre accord :

```bash
python3 scripts/arbre_html.py ma-famille.local.json -o mon-arbre.html --inclure-vivants
python3 scripts/dossier.py ma-famille.local.json --inclure-vivants
python3 scripts/export_gedcom.py ma-famille.local.json -o mon-arbre.ged --inclure-vivants
```

`trous.py` et `priorites.py` affichent les vivants à l'écran, pour vous seul : ce sont les liens les plus importants à prouver.
