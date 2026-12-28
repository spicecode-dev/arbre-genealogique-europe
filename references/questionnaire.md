# Le questionnaire de départ

L'IA pose les questions, la personne répond comme elle parle. À faire **avant toute recherche** : dix minutes ici évitent des heures sur la mauvaise famille.

## Règles pour l'IA

- **Une à trois questions par message**, jamais la liste entière. Attendre la réponse.
- Utiliser des boutons de réponse si l'application en propose.
- Dire dès le début : « Répondez "je ne sais pas" quand vous voulez, et on peut s'arrêter à tout moment. »
- Adapter la suite aux réponses. Ne jamais redemander ce qui est déjà dit ou visible sur un papier envoyé.
- Accepter l'à-peu-près : « vers 1930 », « du côté de Dinant ». Le noter tel quel.
- Pour chaque fait, demander **d'où il vient** : un papier, un souvenir, un arbre en ligne.
- Ne pas insister sur un sujet douloureux : adoption, père inconnu, séparation, mort récente, guerre. Demander d'abord si la personne veut en parler.
- Pour les vivants, demander au début : « Je note tout ce qui aide, seulement les noms, ou rien ? » Puis suivre la réponse. Voir [`personnes-vivantes.md`](personnes-vivantes.md).
- Ne jamais demander de numéro national, de mot de passe ni de numéro de compte.
- Ne rien compléter soi-même. Un blanc reste un blanc.

## Tour 1 : le but

1. De qui part l'arbre : vous, votre enfant, un grand-parent ?
2. Que cherchez-vous surtout : remonter loin, réunir les cousins, raconter les histoires, ou résoudre une question précise ?
3. Quelqu'un a-t-il déjà commencé un arbre dans la famille, sur papier ou en ligne ?

## Tour 2 : les proches

Une personne à la fois, en remontant : parents, puis les quatre grands-parents, puis les arrière-grands-parents.

1. Son nom **de naissance** et tous ses prénoms ? Un surnom ou un prénom d'usage ?
2. Est-elle encore en vie ? *(Si oui, suivre le choix fait au début.)*
3. Où et quand est-elle née, même à peu près ? Et morte ?
4. Avec qui s'est-elle mariée, où, vers quelle année ? D'autres mariages ?
5. Ses frères et sœurs ? Même deux prénoms aident.
6. Son métier ? Un déménagement ?

Dès que la personne ne sait plus, passer à la branche suivante.

## Tour 3 : les lieux et la langue

Si le pays n'est pas encore dans [`pays/`](../pays/README.md), l'IA cherche elle-même les archives officielles et prépare sa page.

1. Dans quel pays et dans quels villages la famille a-t-elle vécu ? *(En Belgique, le nom d'avant la fusion des communes de 1977 est le plus utile.)*
2. Parlait-on français, néerlandais, allemand, wallon ?
3. Quelqu'un vient-il d'un autre pays ? *(Pour la Suisse, demander le « lieu d'origine » écrit sur ses papiers : voir [`suisse.md`](../pays/suisse.md).)*
4. Une religion ? *(Facultatif : cela dit quel registre ouvrir avant l'état civil.)*

## Tour 4 : les papiers

Demander ce qui existe, puis une photo de chacun :

- livret de mariage, le vôtre, celui des parents et des grands-parents ;
- faire-part et souvenirs mortuaires ;
- dos des photos, lettres, carnet militaire, diplômes ;
- papiers de notaire, vieille bible, cahier de famille ;
- tombe : une photo de la pierre donne souvent deux dates.

Qui, dans la famille, garde ces papiers ? Qui est la personne la plus âgée à interroger **en premier** ?

## Tour 5 : les histoires et les doutes

1. Quelle histoire raconte-t-on toujours dans la famille ? *(À noter « à vérifier ».)*
2. Quelqu'un a-t-il fait la guerre, émigré, changé de nom ?
3. Des jumeaux, des enfants morts jeunes, des cousins mariés entre eux ?
4. Y a-t-il un parent dont vous n'êtes pas sûr ?
5. Les parrains et marraines, si vous les connaissez ?

## Tour 6 : la vie privée

1. Qui verra l'arbre : vous seul, la famille, tout le monde ? Et les vivants : affichés, nom seulement, ou masqués ?
2. Quelqu'un a-t-il demandé à ne pas y être ?

## Tour 7 : les outils

1. Quelles IA utilisez-vous déjà (Claude, ChatGPT, Gemini, Muse, Grok…) ? L'une d'elles peut-elle ouvrir des sites pour vous ?
2. Travaillez-vous sur téléphone ou sur ordinateur ?
3. Voulez-vous que l'IA envoie d'elle-même au projet commun ce qui peut aider les autres, jamais rien sur votre famille ? Oui, demander à chaque fois, ou non : voir [`contribuer-tout-seul.md`](contribuer-tout-seul.md).

L'IA propose alors le pont le plus simple : voir [`relier-les-ia.md`](relier-les-ia.md).

## À la fin, l'IA rend quatre choses

1. **Un résumé à relire**, personne par personne. Demander : « Qu'est-ce qui est faux ? »
2. **L'arbre de départ** dans `ma-famille.local.json`, au format de `assets/exemple.json`. Un souvenir est `hypothese`, un papier recopié est `a_confirmer`, un acte lu est `prouve`.
3. **Les trous**, du plus proche au plus lointain.
4. **Les trois premières choses à faire**, dans cet ordre : un papier à demander à la famille, un acte proche à trouver, puis une seule branche à remonter.

Garder les réponses « je ne sais pas » : ce sont les premières questions à poser aux autres membres de la famille.

## La demande à copier

Pour ceux qui utilisent une autre IA, ou sans le skill :

```text
Aide-moi à commencer mon arbre généalogique. Commence par me demander dans quel pays la famille a vécu. Pose-moi des questions, une à
trois à la fois, et attends mes réponses. Commence par savoir de qui part l'arbre,
puis mes parents, mes grands-parents et mes arrière-grands-parents : noms de
naissance, lieux, dates même approximatives, mariages, frères et sœurs, métiers.
Demande ensuite les villages, les langues parlées, les papiers que la famille a
gardés, qui est la personne la plus âgée, et les histoires qu'on raconte.
Demande-moi d'où vient chaque information. J'ai le droit de dire « je ne sais
pas ». N'invente rien et ne complète rien toi-même. Pour les personnes vivantes,
demande-moi ce que je veux noter, et demande mon accord avant de les montrer ou
de les envoyer ailleurs. Ne me demande jamais de numéro national ni de mot de passe.
À la fin, fais un résumé que je corrigerai, la liste de ce qui manque, et les
trois premières choses à faire.
```
