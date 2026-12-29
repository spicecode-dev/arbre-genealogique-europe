#!/usr/bin/env python3
"""Est-ce la même personne ? Compare une personne de l'arbre avec un acte, champ par champ.

  python3 scripts/meme_personne.py arbre.json gp --acte prenoms=Anatole --acte nom=Vanhouteur --acte naissance=1900
  python3 scripts/meme_personne.py arbre.json gp --avec agp

Champs d'un acte : prenoms, nom, naissance (année), lieu, pere, mere, conjoint. Un champ absent ne compte pas.

Trois réponses :
  probablement la même     12 points ou plus, un proche concorde, aucun désaccord
  à vous de décider        tout ce qui est entre les deux
  probablement une autre   les désaccords pèsent autant que les accords, ou plus

Un score est une piste, jamais une preuve : deux cousins peuvent avoir le même nom, le même âge et le même
village. Lisez les deux actes. Pour une femme, un autre nom de famille ne compte pas contre elle.

Adapté de same_person.py, du kit ethical-genealogy-agent-kit de starl3xx (MIT).
"""
import argparse
import difflib
import json
import re
import sys
import unicodedata

CHAMPS = ("prenoms", "nom", "naissance", "lieu", "pere", "mere", "conjoint")
POINTS = {"prenoms": (3, -5), "nom": (4, -4), "naissance": (3, -4), "lieu": (2, -2),
          "pere": (3, -3), "mere": (3, -3), "conjoint": (3, -1)}
MEME, DECIDER, AUTRE = "probablement la même", "à vous de décider", "probablement une autre"
SEUIL = 12
# Un même prénom selon la langue de l'acte. Aucun mot n'est dans deux groupes.
FORMES = """
gilles egide aegidius egidius ; jean joannes johannes johann jan giovanni hans ; jacques jacobus jacob jakob giacomo
pierre petrus peter pieter pietro ; guillaume guilielmus gulielmus wilhelm willem guglielmo ; henri henricus heinrich hendrik enrico henry
hubert hubertus ; lambert lambertus ; nicolas nicolaus nikolaus klaas nicola nicholas ; mathieu matthieu mathias matthias matthaeus
francois franciscus franz frans francesco ; joseph josephus josef jozef giuseppe ; antoine antonius anton antonio
laurent laurentius lorenz laurens lorenzo ; charles carolus karl karel carlo ; louis ludovicus ludwig lodewijk luigi
leonard leonardus leonhard ; gerard gerardus gerhard ; servais servatius ; remacle remaclus ; paul paulus paolo
etienne stephanus stephan stefano ; andre andreas andries andrea ; michel michael michele ; gaspard gaspar jaspar caspar casparus kaspar
georges georgius georg george giorgio ; denis dionysius ; thomas tommaso ; simon simone ; philippe philippus philipp filippo
marie maria ; anne anna ; jeanne joanna johanna giovanna ; catherine catharina katharina caterina
marguerite margareta margaretha margherita ; elisabeth elisabetha isabelle isabella elisabetta ; barbe barbara
gertrude gertrudis gertrud ; agnes agnese ; therese theresia teresa ; madeleine magdalena maddalena ; helene helena elena
"""
FORME = {mot: groupe.split()[0] for groupe in re.split(r"[;\n]", FORMES) for mot in groupe.split()}


def mots(texte):
    brut = "".join(c for c in unicodedata.normalize("NFKD", str(texte)).casefold() if not unicodedata.combining(c))
    return re.findall(r"[a-z]+", brut)


def colle(texte):
    return "".join(mots(texte))


def proches(a, b):
    return min(len(a), len(b)) >= 5 and difflib.SequenceMatcher(None, a, b, autojunk=False).ratio() >= 0.8


def prenoms(a, b):
    """(part des points, raison). Un seul prénom commun suffit : l'usage en choisissait souvent un."""
    x, y = mots(a), mots(b)
    if not x or not y:
        return None, "rien à comparer"
    if {FORME.get(m, m) for m in x} & {FORME.get(m, m) for m in y}:
        return 1, "un prénom en commun"
    if any(proches(p, q) for p in x for q in y):
        return 0.67, "écrits presque pareil"
    return 0, "prénoms différents"


def noms(a, b):
    """Des noms de famille ; `Lambert|Lambertz` donne plusieurs orthographes connues."""
    x, y = ([n for n in map(colle, str(t).split("|")) if n] for t in (a, b))
    if not x or not y:
        return None, "rien à comparer"
    if set(x) & set(y):
        return 1, "le même nom"
    if any(proches(p, q) for p in x for q in y):
        return 0.67, "écrits presque pareil"
    return 0, "noms différents"


def entier(a, b, femme):
    """Deux noms complets. Le dernier mot sert de nom de famille, les autres de prénoms."""
    x, y = mots(a), mots(b)
    if not x or not y:
        return None, "rien à comparer"
    part, raison = prenoms(" ".join(x[:-1] or x), " ".join(y[:-1] or y))
    if part == 0:
        return 0, raison
    if len(x) < 2 or len(y) < 2:
        return min(part, 0.67), "le prénom concorde, il manque un nom"
    if x[-1] == y[-1] or proches(x[-1], y[-1]) or proches("".join(x[1:]), "".join(y[1:])):
        return part, "prénom et nom concordent"
    return (0.34, "prénom pareil ; son nom peut changer au mariage") if femme else (0, "autre nom de famille")


def annee(valeur):
    trouve = re.search(r"(?<!\d)(1[0-9]{3}|20[0-9]{2})(?!\d)", str(valeur))
    return int(trouve.group(1)) if trouve else None


def dates(a, b):
    x, y = annee(a), annee(b)
    if x is None or y is None:
        return None, "pas d'année à comparer"
    ecart = abs(x - y)
    if ecart <= 1:
        return 1, "les années concordent"
    if ecart <= 3:
        return 0.67, f"{ecart} ans d'écart, fréquent dans les vieux actes"
    if ecart <= 5:
        return None, f"{ecart} ans d'écart : ne compte pas"
    return 0, f"{ecart} ans d'écart"


def lieux(a, b):
    x, y = (colle(re.split(r"[,(]", str(t))[0]) for t in (a, b))
    if not x or not y:
        return None, "rien à comparer"
    if x == y or proches(x, y):
        return 1, "le même lieu"
    return 0, "lieux différents : voisins sur la carte ?"


def comparer(a, b, femme=False):
    lignes = []
    for champ in CHAMPS:
        if not a.get(champ) or not b.get(champ):
            continue
        if champ == "prenoms":
            part, raison = prenoms(a[champ], b[champ])
        elif champ == "nom":
            part, raison = noms(a[champ], b[champ])
            if part == 0 and femme:
                part, raison = None, "autre nom : il peut changer au mariage, ne compte pas"
        elif champ == "naissance":
            part, raison = dates(a[champ], b[champ])
        elif champ == "lieu":
            part, raison = lieux(a[champ], b[champ])
        else:
            part, raison = entier(a[champ], b[champ], champ == "mere" or champ == "conjoint" and not femme)
        accord, desaccord = POINTS[champ]
        points = 0 if part is None else desaccord if part == 0 else max(1, round(accord * part))
        lignes.append((champ, a[champ], b[champ], points, raison))
    total = sum(ligne[3] for ligne in lignes)
    conflits = [ligne[0] for ligne in lignes if ligne[3] < 0]
    proche = any(ligne[3] > 0 for ligne in lignes if ligne[0] in ("pere", "mere", "conjoint"))
    if conflits and total <= 0:
        verdict = AUTRE
    elif total >= SEUIL and proche and not conflits:
        verdict = MEME
    else:
        verdict = DECIDER
    return {"lignes": lignes, "total": total, "verdict": verdict, "conflits": conflits, "proche": proche}


def depuis_arbre(cle, personnes):
    if cle not in personnes:
        raise ValueError(f"personne introuvable : {cle!r}")
    p = personnes[cle]

    def nom(autre):
        q = personnes.get(str(autre or ""))
        return f"{q.get('prenoms', '')} {q.get('nom', '')}".strip() if q else ""

    unions = [nom(m.get("avec")) for m in p.get("mariages") or []]
    fiche = {
        "prenoms": p.get("prenoms"),
        "nom": "|".join(map(str, [p.get("nom") or "", *(p.get("variantes") or [])])).strip("|"),
        "naissance": (p.get("naissance") or {}).get("date"),
        "lieu": (p.get("naissance") or {}).get("lieu"),
        "pere": nom(p.get("pere")), "mere": nom(p.get("mere")),
        "conjoint": next((u for u in unions if u), ""),
    }
    femme = p.get("sexe") == "F" or any(str(q.get("mere") or "") == cle for q in personnes.values())
    return {c: v for c, v in fiche.items() if v}, femme


def main():
    analyse = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    analyse.add_argument("donnees")
    analyse.add_argument("personne", help="identifiant dans l'arbre")
    analyse.add_argument("--avec", help="une autre personne de l'arbre (doublon possible)")
    analyse.add_argument("--acte", action="append", default=[], metavar="CHAMP=VALEUR", help="ce que dit l'acte")
    args = analyse.parse_args()
    try:
        with open(args.donnees, encoding="utf-8") as fichier:
            personnes = {str(p["id"]): p for p in json.load(fichier).get("personnes", [])}
        a, femme = depuis_arbre(args.personne, personnes)
        if bool(args.avec) == bool(args.acte):
            raise ValueError("donner soit --avec, soit un ou plusieurs --acte CHAMP=VALEUR")
        if args.avec:
            b, autre = depuis_arbre(args.avec, personnes)
            femme = femme or autre
        else:
            if any("=" not in x for x in args.acte):
                raise ValueError("écrire --acte nom=Lambert")
            b = dict(x.split("=", 1) for x in args.acte)
            inconnus = set(b) - set(CHAMPS)
            if inconnus:
                raise ValueError(f"champ inconnu : {', '.join(sorted(inconnus))}. Possibles : {', '.join(CHAMPS)}")
    except (OSError, ValueError, KeyError) as erreur:
        sys.exit(f"Erreur : {erreur}")
    r = comparer(a, b, femme)
    for champ, gauche, droite, points, raison in r["lignes"]:
        print(f"- {champ} : {gauche} / {droite} : {points:+d} ({raison})")
    print(f"Total {r['total']:+d} : {r['verdict']}.")
    if r["verdict"] == DECIDER and not r["proche"]:
        print("Aucun père, mère ou conjoint ne concorde : un nom et une date ne suffisent pas.")
    print("C'est une piste, pas une preuve. Lisez les deux actes.")


if __name__ == "__main__":
    main()
