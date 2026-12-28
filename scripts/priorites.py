#!/usr/bin/env python3
"""Classe les liens non prouvés : d'abord les plus proches, puis ceux qui portent le plus d'ancêtres."""
import argparse
import json
import sys

from trous import generations, nom


def ascendance(cle, personnes, deja=None):
    deja = set() if deja is None else deja
    for champ in ("pere", "mere"):
        parent = str(personnes[cle].get(champ) or "")
        if parent in personnes and parent not in deja:
            deja.add(parent)
            ascendance(parent, personnes, deja)
    return deja


def priorites(donnees):
    personnes = {str(p["id"]): p for p in donnees.get("personnes", [])}
    parents = {str(p[c]) for p in personnes.values() for c in ("pere", "mere") if p.get(c)}
    racines = [str(c) for c in donnees.get("racines", [])] or [c for c in personnes if c not in parents]
    liste = []
    for cle, niveau in generations(personnes, racines).items():
        for champ in ("pere", "mere"):
            parent = str(personnes[cle].get(champ) or "")
            if parent in personnes and personnes[cle].get(f"statut_{champ}") != "prouve":
                liste.append((niveau, 1 + len(ascendance(parent, personnes)), nom(personnes[cle]), nom(personnes[parent])))
    return sorted(liste, key=lambda x: (x[0], -x[1]))


def main():
    analyse = argparse.ArgumentParser(description=__doc__)
    analyse.add_argument("donnees")
    analyse.add_argument("--max", type=int, default=0)
    args = analyse.parse_args()
    try:
        with open(args.donnees, encoding="utf-8") as fichier:
            liste = priorites(json.load(fichier))
    except (OSError, ValueError, KeyError) as erreur:
        sys.exit(f"Erreur : {erreur}")
    print(f"{len(liste)} lien(s) à prouver")
    for niveau, poids, enfant, parent in liste[: args.max or None]:
        print(f"- [génération {niveau}] {enfant} <- {parent} : {poids} ancêtre(s) en dépendent")


if __name__ == "__main__":
    main()
