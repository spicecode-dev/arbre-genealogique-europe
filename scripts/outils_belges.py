#!/usr/bin/env python3
"""Dates républicaines et délais belges.

  outils_belges.py date "6 fructidor an 10"
  outils_belges.py public naissance 1925
"""
import argparse
import datetime
import re
import sys
import unicodedata

MOIS = ("vendemiaire brumaire frimaire nivose pluviose ventose "
        "germinal floreal prairial messidor thermidor fructidor").split()
# Premier jour de chaque année républicaine, de l'an 1 à l'an 14
DEBUTS = [(1792, 22), (1793, 22), (1794, 22), (1795, 23), (1796, 22), (1797, 22), (1798, 22),
          (1799, 23), (1800, 23), (1801, 23), (1802, 23), (1803, 24), (1804, 23), (1805, 23)]
ROMAINS = {r: n for n, r in enumerate("I II III IV V VI VII VIII IX X XI XII XIII XIV".split(), 1)}
MOIS_FR = ("janvier février mars avril mai juin juillet août septembre octobre novembre décembre").split()
# Délais relevés en décembre 2026, actes dressés avant le 31 mars 2019. À revérifier.
DELAIS = {"naissance": 100, "mariage": 75, "deces": 75, "population": 120}


def sans_accent(texte):
    return unicodedata.normalize("NFKD", texte).encode("ascii", "ignore").decode()


def convertir(texte):
    m = re.fullmatch(r"\s*(\d{1,2})(?:er)?\s+(?:jours?\s+)?(\w+)\s+(?:de\s+l')?an\s+(\w+)\s*", sans_accent(texte), re.I)
    if not m:
        raise ValueError("écrire par exemple : 6 fructidor an 10")
    jour, mois, an = int(m[1]), m[2].lower(), m[3].upper()
    an = int(an) if an.isdigit() else ROMAINS.get(an, 0)
    if not 1 <= an <= len(DEBUTS):
        raise ValueError("l'année va de l'an 1 à l'an 14")
    premier = datetime.date(DEBUTS[an - 1][0], 9, DEBUTS[an - 1][1])
    if mois.startswith("complementaire"):
        maxi, rang = 6 if an in (3, 7, 11) else 5, 12
    elif mois in MOIS:
        maxi, rang = 30, MOIS.index(mois)
    else:
        raise ValueError(f"mois inconnu : {m[2]}")
    if not 1 <= jour <= maxi:
        raise ValueError("jour impossible")
    return premier + datetime.timedelta(days=rang * 30 + jour - 1)


def main():
    analyse = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sous = analyse.add_subparsers(dest="action", required=True)
    sous.add_parser("date").add_argument("texte")
    public = sous.add_parser("public")
    public.add_argument("type", help="naissance, mariage, décès ou population")
    public.add_argument("annee", type=int)
    args = analyse.parse_args()
    try:
        if args.action == "date":
            d = convertir(args.texte)
            print(f"{args.texte} = {'1er' if d.day == 1 else d.day} {MOIS_FR[d.month - 1]} {d.year}")
        else:
            cle = sans_accent(args.type).lower()
            if cle not in DELAIS:
                raise ValueError("type inconnu")
            fin = args.annee + DELAIS[cle]
            etat = "public" if datetime.date.today().year > fin else "pas encore public partout"
            print(f"{args.type} de {args.annee} : {etat} (délai de {DELAIS[cle]} ans, passé après {fin})")
    except ValueError as erreur:
        sys.exit(f"Erreur : {erreur}")


if __name__ == "__main__":
    main()
