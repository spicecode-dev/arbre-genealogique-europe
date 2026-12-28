# Faire son arbre pas à pas

Pour les débutants, dans tous les pays. Les dates et les sites cités en exemple sont belges : pour un autre pays, ouvrez d'abord [`pays/`](pays/README.md).

Une seule branche à la fois. Comptez une soirée pour les étapes 1 à 3.

**Le chemin en bref** : [demander à la famille](#1-rassembler-ce-que-la-famille-sait) → [ouvrir un carnet](#2-ouvrir-un-carnet) → [prouver les plus proches](#3-prouver-dabord-les-plus-proches) → [chercher en ligne](#4-passer-aux-registres-en-ligne) → [lire l'acte](#5-lire-lacte) → [mettre une étiquette](#6-donner-un-niveau-à-chaque-lien) → recommencer.

Un mot inconnu ? Voir [les mots à connaître](README.md#les-mots-à-connaître).

Pas besoin d'une IA pour suivre ce tutoriel : elle aide surtout à lire les vieilles écritures et à ne rien oublier.

## 1. Rassembler ce que la famille sait

**Avec une IA** : laissez-la vous poser les questions. Copiez la demande en bas de [`references/questionnaire.md`](references/questionnaire.md), ou [le texte de la page d'accueil](README.md#commencer-maintenant). Comptez dix minutes. « Je ne sais pas » est une bonne réponse.

**Sans IA** : suivez les mêmes questions, seul ou avec un parent.

Demandez à la personne la plus âgée : les noms de naissance, les villages, les métiers. Demandez surtout les **papiers** : livret de mariage, faire-part, souvenirs de décès, dos des photos. Un message tout prêt : [`modeles/message-famille.md`](modeles/message-famille.md).

Photographiez chaque papier en entier, bien à plat.

## 2. Ouvrir un carnet

Copiez [`modeles/journal.csv`](modeles/journal.csv) dans un tableur. Une ligne par recherche, **même quand vous ne trouvez rien**. Sans lui, vous rouvrirez trois fois la même page.

## 3. Prouver d'abord les plus proches

Parents, puis grands-parents, avec un vrai papier. On croit les connaître, et c'est souvent là qu'il n'y a aucune preuve. Une erreur ici fait tomber toute la branche.

## 4. Passer aux registres en ligne

Créez un compte gratuit sur [Agatha](https://agatha.arch.be/) et sur [FamilySearch](https://www.familysearch.org/). Puis, pour chaque couple :

1. Cherchez le **mariage**. En Belgique, à partir de 1796, il nomme les parents des deux mariés.
2. Passez par la **table des noms**, à la fin de l'année ou du registre.
3. Ouvrez la page de l'acte et lisez-la jusqu'en bas.
4. Recommencez avec les parents que vous venez de trouver.

Où chercher selon l'époque : [`references/sources-belgique.md`](references/sources-belgique.md). Les sites et les registres déjà repérés, province par province : [`registres/`](registres/README.md). Un ancêtre suisse : [`pays/suisse.md`](pays/suisse.md). Italien : [`pays/italie.md`](pays/italie.md). Français, luxembourgeois, allemand ou néerlandais : [`pays/voisins.md`](pays/voisins.md).

## 5. Lire l'acte

Notez ce que vous voyez, sans deviner. Un mot illisible s'écrit `[?]`. Relevez **tous** les noms : témoins, parrain, marraine. Aide pour le français ancien, le latin, l'allemand et le néerlandais : [`references/lire-les-actes.md`](references/lire-les-actes.md).

Avec une IA : donnez la photo de la page entière et le lien, et demandez « Lis cet acte. Dis ce qu'il prouve et ce qu'il ne dit pas ». Puis comparez vous-même les noms et la date avec l'image.

Peu de crédits chez Claude ? Faites ouvrir les pages par une autre IA et gardez Claude pour lire : [`references/economiser-ses-credits.md`](references/economiser-ses-credits.md).

## 6. Donner un niveau à chaque lien

- **Prouvé** : vous avez lu un acte qui nomme les deux personnes.
- **À confirmer** : relevé, avis de décès, arbre en ligne.
- **Hypothèse** : même nom, âge possible, souvenir.

**Exemple inventé.** Vous cherchez les parents d'Anatole Vanhouture. L'arbre d'un inconnu dit « fils de Fulgence » : c'est une hypothèse. Une liste de baptêmes dit la même chose : à confirmer. Vous ouvrez l'acte de mariage d'Anatole et vous lisez « fils de Fulgence » : c'est prouvé.

Marquez clairement tout ce qui n'est pas prouvé. Un trou honnête vaut mieux qu'un ancêtre faux.

## 7. Quand on bloque

1. Remplissez une [`fiche mystère`](modeles/fiche-mystere.md).
2. Cherchez les **frères et sœurs** : leurs actes disent parfois ce que le vôtre tait.
3. Comparez les **témoins et les parrains**. S'ils reviennent d'un acte à l'autre, vous tenez la bonne famille.
4. Un registre manque ? Écrivez aux archives : [`modeles/courriel-archives.md`](modeles/courriel-archives.md).
5. Une heure sans rien de neuf ? Notez où vous en êtes et changez de branche.

Deux familles possibles ? Gardez la plus probable dans l'arbre et rangez l'autre **à part**, avec ses sources. Un nouvel acte peut tout inverser.

## 8. Mettre en page

**Avec une IA** : demandez « Mets mon arbre dans le format de `assets/exemple.json`, puis fais-en une page web ». Rien à taper vous-même.

**À la main, sur ordinateur** : recopiez vos données dans un fichier `ma-famille.local.json`, sur le modèle de [`assets/exemple.json`](assets/exemple.json), puis :

```bash
python3 scripts/priorites.py ma-famille.local.json
python3 scripts/trous.py ma-famille.local.json
python3 scripts/arbre_html.py ma-famille.local.json -o mon-arbre.html
python3 scripts/export_gedcom.py ma-famille.local.json -o mon-arbre.ged
```

La première commande dit quoi prouver d'abord. Les deux dernières créent une page web et un fichier pour Gramps, Geneanet ou Heredis.

Envie d'une carte, d'un récit ou d'une enquête à suspense ? Les textes à copier : [`modeles/demande-complete.md`](modeles/demande-complete.md#les-résultats-à-offrir).

## 9. Partager sans gêner personne

- Personnes vivantes : c'est vous qui décidez ce qui est montré, et à qui. Demandez-leur avant de partager : [`references/personnes-vivantes.md`](references/personnes-vivantes.md).
- Pas de photo d'acte récent, d'adresse ni de numéro.
- Les photos des registres appartiennent souvent à un service d'archives. Partagez le lien plutôt que l'image, ou lisez d'abord ses conditions.
- Ne mettez jamais votre arbre dans un dépôt GitHub public.
