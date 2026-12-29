# Faire son arbre généalogique avec l'IA

**Gratuit, sans publicité et ouvert à tous. L'Europe pour commencer, surtout la Belgique et la Suisse. Tous les pays sont bienvenus.**

Votre IA vous pose des questions, vous aide à trouver les actes et à les lire. Elle vous dit toujours ce qui est **prouvé** et ce qui ne l'est pas. Pas besoin de savoir programmer, ni de connaître la généalogie.

## Commencer maintenant

1. Copiez ce texte.
2. Collez-le dans votre IA : Claude, ChatGPT, Gemini, Muse, Grok…
3. Répondez comme vous parlez. « Je ne sais pas » est une bonne réponse.

```text
Aide-moi à faire mon arbre généalogique avec ce projet :
https://github.com/spicecode-dev/arbre-genealogique-europe

Lis d'abord SKILL.md et references/questionnaire.md.
Si tu ne peux pas ouvrir le lien, dis-le-moi, ne devine pas.

Demande-moi dans quel pays ma famille a vécu, puis pose-moi
les questions du questionnaire, une à trois à la fois.
N'invente jamais un nom ni une date.
```

**Votre IA ne peut pas ouvrir le lien ?** Copiez plutôt [ce texte](references/questionnaire.md#la-demande-à-copier), qui marche sans lien.

**Vous savez déjà pas mal de choses ?** Remplissez [la demande complète](modeles/demande-complete.md) : une fiche à compléter d'un coup, avec des idées de carte, d'histoires et d'enquête.

**Pas d'IA ?** Suivez le [tutoriel pas à pas](TUTORIEL.md) avec un carnet.

## Comment ça marche

1. **Vous racontez** ce que la famille sait, et vous photographiez les vieux papiers.
2. **L'IA dit où chercher** : quel pays, quel registre, quelles années.
3. **Vous ouvrez l'acte ensemble** et vous le lisez.
4. **Chaque lien reçoit une étiquette**, puis on remonte d'une génération.

| Étiquette | Ce que ça veut dire |
| --- | --- |
| **prouvé** | l'acte d'origine a été vu et lu |
| **à confirmer** | vu dans une liste, un avis de décès ou l'arbre de quelqu'un d'autre |
| **hypothèse** | une déduction ou un souvenir de famille |

![Exemple d'arbre : chaque personne porte une étiquette « prouvé », « à confirmer » ou « hypothèse »](assets/exemple.png)

*Famille inventée. On voit d'un coup d'œil ce qui est sûr.*

## Votre pays

| Pays | Où chercher |
| --- | --- |
| Belgique | [par époque](references/sources-belgique.md), ou [par province](registres/README.md) |
| Suisse | [par canton](pays/suisse.md) |
| Italie | [par région](pays/italie.md) |
| France, Luxembourg, Allemagne, Pays-Bas | [premiers liens](pays/voisins.md) |
| Un autre pays | [votre IA prépare la page](pays/README.md), et elle servira aux suivants |

## Questions fréquentes

**C'est vraiment gratuit ?** Le projet, oui. Les grands sites d'archives aussi, parfois avec un compte gratuit. Seuls certains sites ou certaines copies d'actes sont payants : c'est indiqué.

**Quelqu'un verra-t-il ma famille ?** Pas ici : votre arbre ne vient jamais dans ce projet, seules les adresses de registres sont partagées. Ce que vous écrivez à votre IA suit les règles de cette IA. Pour les personnes vivantes, [c'est vous qui décidez](references/personnes-vivantes.md).

**L'IA peut-elle se tromper ?** Oui, surtout sur les noms écrits à la main. Regardez toujours l'image vous-même avant de dire « prouvé ».

**Je n'ai plus de crédits.** Une IA gratuite peut ouvrir les pages pendant qu'une autre les lit : [comment faire](references/economiser-ses-credits.md).

**Ça marche sur téléphone ?** Oui, pour les questions, la recherche et la lecture. Un ordinateur est plus pratique pour les registres et la page web.

**Je suis bloqué.** Remplissez une [fiche mystère](modeles/fiche-mystere.md), puis voyez [l'étape 7 du tutoriel](TUTORIEL.md#7-quand-on-bloque).

## Les mots à connaître

| Mot | Sens |
| --- | --- |
| **acte** | le texte officiel d'une naissance, d'un mariage ou d'un décès |
| **état civil** | les actes tenus par la commune |
| **registre paroissial** | les actes tenus par l'église, avant l'état civil |
| **table** | la liste des noms, souvent à la fin du registre |
| **vue** | le numéro de l'image sur le site, différent du numéro de page |
| **numéro Sosa** | le numéro d'un ancêtre : vous êtes le 1, votre père le 2, votre mère la 3 |
| **relevé** ou **index** | une liste recopiée par quelqu'un : pratique, mais pas une preuve |

## Pour aller plus loin

- [Qui peut chercher sur quel site : vous, ou l'IA ?](references/qui-peut-chercher.md)
- [Comprendre un vieil acte](references/lire-les-actes.md), en français, latin, allemand ou néerlandais
- [Faire travailler plusieurs IA ensemble](references/relier-les-ia.md)
- [Modèles à recopier](modeles) : demande complète, carnet, message à la famille, courriel aux archives

## Aider le projet

Vous avez trouvé un bon registre, un lien mort ou les sources de votre pays ? **Partagez-les : le suivant gagnera des heures.** Votre IA peut préparer le texte, ou [l'envoyer elle-même](references/contribuer-tout-seul.md) si vous êtes d'accord. Tout est expliqué dans [« Aider »](CONTRIBUTING.md). Jamais de donnée sur votre famille.

---

<details>
<summary><b>Installer comme skill dans Claude (facultatif)</b></summary>

Un « skill » est un mode d'emploi que Claude garde sous la main. Vous n'aurez plus à coller le texte de départ : dites « commence mon arbre ».

- **Application Claude** : bouton vert *Code*, puis *Download ZIP*, et ajoutez ce fichier dans les réglages des skills, si votre compte le permet.
- **Claude Code** : copiez ce dossier dans `~/.claude/skills/arbre-genealogique-europe`.

</details>

<details>
<summary><b>Outils pour ordinateur (facultatif)</b></summary>

Ils demandent Python 3, sans rien d'autre à installer. Votre IA peut les lancer pour vous.

| Outil | Ce qu'il fait |
| --- | --- |
| `scripts/priorites.py` | dit quels liens prouver d'abord |
| `scripts/trous.py` | montre ce qui manque et les âges impossibles |
| `scripts/preuves.py` | relit ce qui est marqué « prouvé » et dit ce qui ne tient pas |
| `scripts/meme_personne.py` | compare un acte et une personne : la même, ou un homonyme ? |
| `scripts/vivants.py` | dit qui sera masqué comme personne vivante, et pourquoi |
| `scripts/arbre_html.py` | fait la page web de l'image ci-dessus |
| `scripts/dossier.py` | fait une fiche par personne |
| `scripts/export_gedcom.py` | fait un fichier pour Gramps, Geneanet ou Heredis |
| `scripts/outils_belges.py` | convertit les dates républicaines, calcule les délais belges |
| `scripts/relais.py` | passe une demande à une autre IA |
| `scripts/contribuer.py` | envoie une trouvaille au projet, avec votre accord |
| `scripts/verifier_avant_partage.py` | cherche des données personnelles avant de publier |

</details>

<details>
<summary><b>Vous copiez ce projet sur GitHub ? À lire avant</b></summary>

Ne mettez pas votre arbre dans une copie publique. Gardez-le dans un fichier `*.local.json`, que git ignore. Cela protège l'envoi avec git, pas les fichiers glissés à la main sur le site. Avant de publier :

```bash
python3 scripts/verifier_avant_partage.py . --noms VotreNom,AutreNom
```

Pour la personne qui tient le projet : [`MAINTENIR.md`](MAINTENIR.md).

</details>

## Merci

Adaptation de [arbre-genealogique](https://github.com/glm02/arbre-genealogique) de glm02. Des règles de contrôle s'inspirent de [genesearch](https://github.com/datamoc/genesearch) de datamoc, de [paper-trail](https://github.com/nachoiacovino/skills/tree/main/skills/paper-trail) de Nacho Iacovino, d'[ethical-genealogy-agent-kit](https://github.com/starl3xx/ethical-genealogy-agent-kit) de starl3xx (sites réservés à l'humain, personnes vivantes, homonymes, citations), d'un article de Cemini23 sur l'Italie, et de celui de Baptiste Dubois, « Faites votre arbre généalogique avec l'IA » (X, 23 décembre 2026).

Licence [MIT](LICENSE) : libre à copier, modifier et partager.
