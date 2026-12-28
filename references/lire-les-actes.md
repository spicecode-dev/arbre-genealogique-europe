# Lire les actes

## Formules en français

| Dans l'acte | Sens |
| --- | --- |
| « feu Jean » | Jean est mort à cette date |
| « de relevée » | de l'après-midi |
| « cejourd'hui » | aujourd'hui |
| « officier de l'état civil » | bourgmestre ou échevin en Belgique, maire en France |
| « septante », « nonante » | 70, 90 |
| « aïeul », « aïeule » | grand-père, grand-mère |
| « veuf en premières noces de » | sa première femme est morte |
| « ménagère », « journalier », « cultivateur » | femme au foyer, ouvrier à la journée, paysan |

Au mariage, si les parents sont morts, l'acte nomme parfois les **grands-parents**, avec la date de leur mort. C'est l'acte le plus riche qu'on puisse trouver.

## Allemand (Allemagne, Suisse, est de la Belgique)

| Allemand | Français |
| --- | --- |
| Geburt, Heirath, Sterbefall | naissance, mariage, décès |
| Sohn von, Tochter von | fils de, fille de |
| Taglöhner, Ackerer, Schullehrer | journalier, cultivateur, instituteur |
| Wittwer, Wittwe | veuf, veuve |
| Vormittags, Nachmittags | le matin, l'après-midi |
| beide verstorben | tous deux morts |

## Néerlandais

| Néerlandais | Français |
| --- | --- |
| geboorte, huwelijk, overlijden | naissance, mariage, décès |
| zoon van, dochter van | fils de, fille de |
| landbouwer, dagloner | cultivateur, journalier |
| weduwnaar, weduwe | veuf, veuve |

## Latin (paroisses)

| Latin | Français |
| --- | --- |
| baptizatus est | a été baptisé |
| filius legitimus, filia legitima | fils, fille d'un couple marié |
| suscepit, susceptores, suscipientibus | parrain et marraine |
| matrimonium inivit, contraxit (souvent « mtrium ») | s'est marié |
| testibus, coram | témoins, devant |
| viduus, vidua | veuf, veuve |
| ex, parochianus de | du village de, de la paroisse de |
| dedi litteras dimissoriales | le mariage aura lieu dans une autre paroisse |
| factis proclamationibus, factis faciendis | après les bans, formalités faites |
| remissis juribus | sans rien faire payer |
| vagorum, extraneorum | gens sans domicile fixe, étrangers à la paroisse |
| gemelli, posthumus | jumeaux, né après la mort du père |
| hac 7bris, 8bris, 9bris, Xbris | en septembre, octobre, novembre, décembre |
| obiit, sepultus | est mort, enterré |
| Aegidius, Hubertus, Joannes | Gilles, Hubert, Jean |

## Italien

Les mots utiles sont dans [`pays/italie.md`](../pays/italie.md#mots-utiles).

## Calendrier républicain

Utilisé en France et en Belgique jusqu'à la fin de 1805. Garder la date d'origine et la conversion :

```bash
python3 scripts/outils_belges.py date "6 fructidor an 10"
```

## Pièges vécus

- Un nom mal lu fait chercher une famille qui n'existe pas. Comparer avec la signature et avec le même nom ailleurs dans le registre.
- L'âge déclaré peut être faux de quinze ans. Croire d'abord une date de naissance écrite dans un acte de mariage.
- Deux frères ou deux sœurs peuvent porter le même prénom, surtout si le premier est mort petit.
- Un arbre en ligne peut contenir un nom mal lu. Chercher un nom du même village qui lui ressemble.
- Le nombre écrit au milieu de la page est parfois le jour, pas le numéro de page.
- Deux actes de suite, le même jour, avec les mêmes parents : des jumeaux.
