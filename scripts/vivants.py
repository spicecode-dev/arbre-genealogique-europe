#!/usr/bin/env python3
"""Dit qui doit être traité comme vivant, même quand personne ne l'a noté.

  python3 scripts/vivants.py ma-famille.local.json

Une personne compte comme vivante sauf si :
  - un décès ou une sépulture est noté ;
  - elle est forcément née il y a plus de 110 ans (sa date, son mariage ou ses descendants le montrent) ;
  - vous avez écrit "vivant": false, parce que vous savez qu'elle est décédée.
Rien n'est connu : vivante, par prudence.

Règle reprise du kit ethical-genealogy-agent-kit de starl3xx (MIT).
"""
import argparse
import datetime
import json
import re
import sys

LIMITE = 110      # au-delà de cet âge, on ne compte plus la personne comme vivante
AGE_PARENT = 12   # un parent a au moins cet âge à la naissance d'un enfant ou à son mariage
MARGE = 10        # « vers 1915 » peut vouloir dire 1925


def annee_max(donnee):
    """La dernière année possible d'un événement, ou None si on ne peut pas la connaître."""
    texte = str((donnee or {}).get("date") or "").lower()
    annees = [int(a) for a in re.findall(r"(?<!\d)(1[0-9]{3}|20[0-9]{2})(?!\d)", texte)]
    if not annees or re.search(r"\b(après|apres|depuis)\b", texte):
        return None
    flou = re.search(r"\b(vers|environ|env|ca|circa|estimée?)\b|[?~±]", texte)
    return max(annees) + (MARGE if flou else 0)


def decede(personne):
    return any((personne.get(c) or {}).get(x) for c in ("deces", "sepulture") for x in ("date", "lieu"))


def naissances_max(personnes):
    """Pour chaque personne, la dernière année de naissance possible."""
    bornes = {}
    for cle, p in personnes.items():
        possibles = [annee_max(p.get(c)) for c in ("naissance", "bapteme", "deces", "sepulture")]
        possibles += [a - AGE_PARENT for a in map(annee_max, p.get("mariages") or []) if a]
        possibles = [a for a in possibles if a]
        if possibles:
            bornes[cle] = min(possibles)
    # Un parent est né avant ses enfants : on remonte de génération en génération.
    for _ in range(len(personnes)):
        change = False
        for cle, p in personnes.items():
            if cle not in bornes:
                continue
            for champ in ("pere", "mere"):
                parent = str(p.get(champ) or "")
                borne = bornes[cle] - AGE_PARENT
                if parent in personnes and borne < bornes.get(parent, 9999):
                    bornes[parent] = borne
                    change = True
        if not change:
            break
    return bornes


def presumes(donnees, aujourd_hui=None):
    """{identifiant: raison} pour chaque personne à traiter comme vivante."""
    an = aujourd_hui or datetime.date.today().year
    personnes = {str(p["id"]): p for p in donnees.get("personnes", []) if "id" in p}
    bornes = naissances_max(personnes)
    resultat = {}
    for cle, p in personnes.items():
        if p.get("vivant") is False:
            continue
        if p.get("vivant"):
            resultat[cle] = "noté vivant"
        elif decede(p):
            continue
        elif cle not in bornes:
            resultat[cle] = "aucune date, aucun décès noté"
        elif an - bornes[cle] <= LIMITE:
            resultat[cle] = f"né(e) au plus tard en {bornes[cle]}, aucun décès noté"
    return resultat


def marquer(donnees, aujourd_hui=None):
    """Une copie de l'arbre où chaque personne présumée vivante porte "vivant": true."""
    qui = presumes(donnees, aujourd_hui)
    return {**donnees, "personnes": [{**p, "vivant": str(p["id"]) in qui} if "id" in p else p
                                     for p in donnees.get("personnes", [])]}


def avertir(donnees):
    """Prévient à l'écran quand des personnes sont masquées sans avoir été notées vivantes."""
    nombre = sum(raison != "noté vivant" for raison in presumes(donnees).values())
    if nombre:
        print(f"Par prudence, {nombre} personne(s) sans décès noté comptent comme vivantes. "
              "La liste : python3 scripts/vivants.py VOTRE-FICHIER", file=sys.stderr)


def main():
    analyse = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    analyse.add_argument("donnees", help="fichier JSON de l'arbre")
    args = analyse.parse_args()
    try:
        with open(args.donnees, encoding="utf-8") as fichier:
            donnees = json.load(fichier)
        qui = presumes(donnees)
    except (OSError, ValueError) as erreur:
        sys.exit(f"Erreur : {erreur}")
    noms = {str(p.get("id")): f"{p.get('prenoms', '')} {p.get('nom', '')}".strip() for p in donnees.get("personnes", [])}
    print(f"{len(qui)} personne(s) à traiter comme vivantes, sur {len(noms)}")
    for cle, raison in qui.items():
        print(f"- {noms[cle] or cle} : {raison}")
    if qui:
        print('Décès connu ? Notez-le. Décédée sans date connue ? Écrivez "vivant": false.')


if __name__ == "__main__":
    main()
