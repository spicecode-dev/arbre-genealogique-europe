#!/usr/bin/env python3
"""Relit tout ce qui est marqué « prouvé » et dit ce qui ne tient pas encore.

  python3 scripts/preuves.py ma-famille.local.json

Une source peut porter une "citation" : les mots exacts de l'acte, tels qu'ils sont écrits. L'outil vérifie que
la citation d'un lien prouvé nomme bien le parent. Il ne lit pas l'acte : c'est vous qui regardez l'image.

Idée reprise de claims.py, du kit ethical-genealogy-agent-kit de starl3xx (MIT).
"""
import argparse
import json
import re
import sys

from meme_personne import colle, mots, prenoms, proches
from trous import nom

INDEX = re.compile(r"\b(tables?|relev[ée]s?|index|geneanet|arbres? en ligne|avis de d[ée]c[èe]s|faire-part)\b", re.I)


def cite(citation, parent):
    """La citation porte-t-elle un prénom du parent et son nom, ou une orthographe proche ?"""
    lus = mots(citation)
    suites = lus + ["".join(lus[i:i + n]) for n in (2, 3) for i in range(len(lus) - n + 1)]
    connus = [n for n in map(colle, [parent.get("nom") or "", *(parent.get("variantes") or [])]) if n]
    famille = not connus or any(n == s or proches(n, s) for n in connus for s in suites)
    return famille and prenoms(parent.get("prenoms") or "", citation)[0] != 0


def controle(donnees):
    personnes = {str(p["id"]): p for p in donnees.get("personnes", [])}
    graves, conseils = [], []
    for p in personnes.values():
        sources = p.get("sources") or []
        liens = [(c, personnes[str(p[c])]) for c in ("pere", "mere")
                 if str(p.get(c) or "") in personnes and p.get(f"statut_{c}") == "prouve"]
        if p.get("statut") != "prouve" and not liens:
            continue
        if not sources:
            graves.append(f"{nom(p)} : « prouvé » sans aucune source")
            continue
        if all(INDEX.search(str(s.get("libelle", ""))) for s in sources):
            graves.append(f"{nom(p)} : « prouvé » seulement par une liste ou un avis. L'acte a-t-il été lu ?")
        citations = " / ".join(str(s["citation"]) for s in sources if s.get("citation"))
        for champ, parent in liens:
            role = "le père" if champ == "pere" else "la mère"
            if not citations:
                conseils.append(f"{nom(p)} : lien avec {role} ({nom(parent)}), recopier les mots de l'acte dans \"citation\"")
            elif not cite(citations, parent):
                graves.append(f"{nom(p)} : la citation ne nomme pas {role} ({nom(parent)})")
    return graves, conseils


def main():
    analyse = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    analyse.add_argument("donnees")
    args = analyse.parse_args()
    try:
        with open(args.donnees, encoding="utf-8") as fichier:
            graves, conseils = controle(json.load(fichier))
    except (OSError, ValueError, KeyError) as erreur:
        sys.exit(f"Erreur : {erreur}")
    for ligne in graves:
        print(f"! {ligne}")
    for ligne in conseils:
        print(f"- {ligne}")
    print(f"{len(graves)} point(s) à corriger, {len(conseils)} citation(s) à ajouter.")
    sys.exit(1 if graves else 0)


if __name__ == "__main__":
    main()
