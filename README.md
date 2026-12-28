# Faire son arbre généalogique avec l'IA

**Belgique et Suisse pour commencer, ouvert à tous les pays.**

**Un projet commun de généalogie.** Chacun fait son arbre chez soi, en privé. Ce qui sert à tous, on le partage ici : où est le bon registre, à quelle page, comment lire un acte, quelle erreur éviter.

Une méthode, des modèles et des outils pour construire et **vérifier** son arbre, acte par acte. La méthode marche partout. Les listes de registres couvrent surtout la Belgique et la Suisse. Français, Luxembourgeois ou d'ailleurs : [votre IA peut ouvrir la page de votre pays](pays/README.md), et les suivants en profitent. Tout sert à la main. C'est aussi un skill pour Claude, qui lit les actes et dit ce qui est prouvé et ce qui ne l'est pas.

## Par où commencer

| Vous voulez | Ouvrez |
| --- | --- |
| que l'IA vous pose les bonnes questions pour commencer | [`references/questionnaire.md`](references/questionnaire.md) |
| faire votre arbre, sans rien connaître | [`TUTORIEL.md`](TUTORIEL.md) |
| choisir votre pays, ou en ajouter un | [`pays/`](pays/README.md) |
| savoir où chercher en Belgique | [`references/sources-belgique.md`](references/sources-belgique.md) |
| les sites et registres de votre province belge | [`registres/`](registres/README.md) |
| relier Claude, ChatGPT, Gemini, Muse ou Grok | [`references/relier-les-ia.md`](references/relier-les-ia.md) |
| chercher en Suisse | [`pays/suisse.md`](pays/suisse.md) |
| chercher en France, au Luxembourg, en Allemagne ou aux Pays-Bas | [`pays/voisins.md`](pays/voisins.md) |
| dépenser moins de crédits d'IA | [`references/economiser-ses-credits.md`](references/economiser-ses-credits.md) |
| comprendre un vieil acte | [`references/lire-les-actes.md`](references/lire-les-actes.md) |
| recopier un journal, une fiche ou un courriel | [`modeles/`](modeles) |

Adaptation, d'abord pour la Belgique, de [arbre-genealogique](https://github.com/glm02/arbre-genealogique) de glm02. Les règles de vérification s'inspirent aussi de [genesearch](https://github.com/datamoc/genesearch) de datamoc. Merci à eux.

## Installer le skill (facultatif)

**Dans l'application Claude** : télécharger ce dépôt en zip (bouton vert *Code*, puis *Download ZIP*) et l'ajouter dans les réglages des skills, si votre compte le permet.

**Dans Claude Code** : copier ce dossier dans `~/.claude/skills/arbre-genealogique-belge`.

Les scripts demandent Python 3, sans rien d'autre à installer.

## S'en servir

Dites « commence mon arbre » : l'IA vous pose des questions, quelques-unes à la fois. Ou dites simplement ce que vous savez :

```text
Aide-moi à faire mon arbre. Mon arrière-grand-père s'appelait Anatole
Vanhouture, né vers 1899 près de Bruyère-sur-Hoëgne.
```

| Vous demandez | Il fait |
| --- | --- |
| « Lis cet acte » (avec une photo) | recopie l'acte, sans deviner ce qui est illisible |
| « Vérifie mon arbre » | classe les liens à prouver, les plus importants d'abord |
| « Que veut dire 6 fructidor an 10 ? » | 24 août 1802 |
| « Prépare une demande pour une autre IA » | une consigne claire, avec toutes les sources à fournir |
| « Mets mon arbre en page web » | une page à ouvrir dans le navigateur |

## Les niveaux de preuve

| Statut | Sens |
| --- | --- |
| **prouvé** | l'acte original a été vu et lu |
| **à confirmer** | relevé, index, avis de décès, arbre en ligne |
| **hypothèse** | déduction ou souvenir de famille |

## La méthode en huit règles

1. Commencer par les générations proches. Une erreur près de la racine fait tomber toute la branche.
2. Lire d'abord l'acte de mariage : il nomme les parents des deux mariés.
3. Aller de la table des noms à la photo de l'acte.
4. Un arbre en ligne est une piste, jamais une preuve.
5. Même nom ne veut pas dire même personne : il faut deux autres points communs.
6. Noter aussi ce qu'on ne trouve pas.
7. Lire la page jusqu'en bas, soi-même. Un « rien vu » d'une IA n'est pas un résultat.
8. Deux familles possibles : la plus probable dans l'arbre, l'autre gardée à part.

## Contenu

| Fichier | Rôle |
| --- | --- |
| `TUTORIEL.md` | le pas à pas pour débuter |
| `SKILL.md` | la méthode complète, pour l'IA |
| `references/questionnaire.md` | les questions de départ, posées par l'IA |
| `references/sources-belgique.md` | où chercher en Belgique, selon la période |
| `registres/` | sites et registres, un fichier par province belge |
| `pays/` | Suisse, pays voisins, et comment ajouter le vôtre |
| `references/economiser-ses-credits.md` | répartir le travail entre plusieurs IA |
| `references/lire-les-actes.md` | formules en français, allemand, néerlandais et latin |
| `references/travailler-a-plusieurs-ia.md` | consigne type et contrôle des réponses |
| `modeles/` | journal, fiche mystère, messages, courriel aux archives, contribution, page d'un pays, carnet partagé des IA |
| `scripts/priorites.py` | les liens à prouver d'abord |
| `scripts/trous.py` | ce qui manque, et les âges impossibles |
| `scripts/outils_belges.py` | dates républicaines et délais belges |
| `scripts/arbre_html.py` | arbre en page web |
| `scripts/dossier.py` | une fiche par personne et un journal |
| `scripts/export_gedcom.py` | fichier pour les logiciels de généalogie |
| `references/relier-les-ia.md` | faire travailler plusieurs IA ensemble |
| `references/contribuer-tout-seul.md`, `scripts/contribuer.py` | laisser l'IA envoyer ses trouvailles au projet |
| `MAINTENIR.md`, `projet.json` | pour la personne qui tient le projet |
| `scripts/relais.py` | passer une demande à une autre IA, sur ordinateur |
| `scripts/verifier_avant_partage.py` | cherche des données personnelles avant de publier |
| `assets/exemple.json` | exemple inventé |

## Vie privée

Ce dossier ne contient aucune vraie famille. **Ne mettez pas votre arbre dans une copie publique** : gardez-le dans un fichier `*.local.json`, que git ignore. Pour les personnes vivantes, **c'est vous qui décidez** : l'IA peut les noter dans votre arbre privé, et demande votre accord avant de les montrer ou de les envoyer. Voir [`references/personnes-vivantes.md`](references/personnes-vivantes.md).

Attention : `.gitignore` protège l'envoi avec git, pas les fichiers glissés à la main sur le site de GitHub. Avant de publier :

```bash
python3 scripts/verifier_avant_partage.py . --noms VotreNom,AutreNom
```

## Aider

**Vos trouvailles servent à tous.** Un pays qui manque, un registre repéré, un lien mort, une meilleure règle : votre IA peut préparer le texte, vous le relisez et vous l'envoyez. Elle peut aussi [envoyer d'elle-même](references/contribuer-tout-seul.md), si vous lui avez dit oui une fois. Voir [`CONTRIBUTING.md`](CONTRIBUTING.md). Jamais de donnée personnelle.

## Licence

[MIT](LICENSE).

## Merci

Plusieurs règles sur le contrôle, le carnet et le courriel aux archives s'inspirent de l'article de Baptiste Dubois, « Faites votre arbre généalogique avec l'IA » (X, 23 décembre 2026).

Certaines règles de contrôle s'inspirent de [paper-trail](https://github.com/nachoiacovino/skills/tree/main/skills/paper-trail), de Nacho Iacovino.
