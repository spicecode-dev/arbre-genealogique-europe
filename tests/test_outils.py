"""python3 -m unittest discover -s tests"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "scripts"))
import arbre_html, dossier, export_gedcom, meme_personne as mp, preuves, vivants  # noqa: E402


def arbre(*personnes):
    return {"titre": "Fictif", "racines": [personnes[0]["id"]], "personnes": list(personnes)}


class Vivants(unittest.TestCase):
    def qui(self, *personnes):
        return set(vivants.presumes(arbre(*personnes), 2026))

    def test_regles(self):
        cas = [({}, True), ({"naissance": {"date": "1936"}}, True), ({"naissance": {"date": "1916"}}, True),
               ({"naissance": {"date": "1915"}}, False), ({"naissance": {"date": "vers 1910"}}, True),
               ({"naissance": {"date": "après 1880"}}, True), ({"naissance": {"date": "1936"}, "vivant": False}, False),
               ({"naissance": {"date": "1936"}, "deces": {"date": "2004"}}, False), ({"deces": {}}, True),
               ({"mariages": [{"date": "1920"}]}, False), ({"mariages": [{"date": "1958"}]}, True),
               ({"vivant": True, "naissance": {"date": "1850"}}, True)]
        for champs, attendu in cas:
            self.assertEqual(self.qui({"id": "a", **champs}) == {"a"}, attendu, champs)

    def test_remonte_les_generations(self):
        self.assertEqual(self.qui({"id": "a", "naissance": {"date": "1930"}, "deces": {"date": "1999"}, "pere": "b"},
                                  {"id": "b", "pere": "c"}, {"id": "c"}), {"b"})
        self.assertEqual(self.qui({"id": "a", "naissance": {"date": "1980"}, "pere": "b"}, {"id": "b"}), {"a", "b"})

    def test_oubli_masque_partout(self):
        d = arbre({"id": "x", "prenoms": "Zélie", "nom": "Oubliée", "naissance": {"date": "3 mai 1990", "lieu": "Secretville"},
                   "sources": [{"libelle": "Acte", "citation": "Zélie Oubliée"}], "faits": [{"texte": "Zélie Oubliée"}]})
        with tempfile.TemporaryDirectory() as t:
            dossier.ranger(d, Path(t))
            fiches = "".join(f.read_text() + f.name for f in Path(t).rglob("*.md"))
        for sortie in (arbre_html.Arbre(d).page(), export_gedcom.gedcom(d), fiches):
            for secret in ("Oubliée", "Zélie", "Secretville", "1990", "zelie"):
                self.assertNotIn(secret, sortie)
        self.assertIn("Oubliée", arbre_html.Arbre(d, True).page())
        self.assertIn("Oubliée", export_gedcom.gedcom(d, True))


class MemePersonne(unittest.TestCase):
    A = {"prenoms": "Gilles", "nom": "Bruyerre", "naissance": "1720", "lieu": "Fagnebois", "pere": "Jean Bruyerre"}

    def verdict(self, femme=False, **b):
        return mp.comparer(self.A, b, femme)["verdict"]

    def test_verdicts(self):
        self.assertEqual(self.verdict(prenoms="Aegidius", nom="Bruyerres", naissance="1721", lieu="Fagnebois", pere="Joannes Bruyerre"), mp.MEME)
        self.assertEqual(self.verdict(prenoms="Gilles", nom="Bruyerre", naissance="1720", lieu="Fagnebois"), mp.DECIDER)
        self.assertEqual(self.verdict(prenoms="Pierre", nom="Bruyerre", naissance="1723", pere="Jean Bruyerre"), mp.DECIDER)
        self.assertEqual(self.verdict(prenoms="Pierre", nom="Lambert", naissance="1750"), mp.AUTRE)

    def test_femme_mariee(self):
        self.assertFalse(mp.comparer({"prenoms": "Anne", "nom": "Tamarelle"}, {"prenoms": "Anna", "nom": "Martin"}, True)["conflits"])

    def test_prenoms_sans_doublon(self):
        mots = mp.FORMES.replace(";", " ").split()
        self.assertEqual(len(mots), len(set(mots)))


class Preuves(unittest.TestCase):
    def test_controle(self):
        pere = {"id": "p", "prenoms": "Jean", "nom": "Van Houture"}
        def graves(*sources):
            e = {"id": "e", "prenoms": "Luc", "nom": "Van Houture", "statut": "prouve", "pere": "p", "statut_pere": "prouve", "sources": list(sources)}
            return preuves.controle(arbre(e, pere))
        self.assertEqual(len(graves()[0]), 1)
        self.assertEqual([len(x) for x in graves({"libelle": "Acte n° 3"})], [0, 1])
        self.assertEqual(len(graves({"libelle": "Relevé Geneanet"})[0]), 1)
        self.assertEqual(graves({"libelle": "Acte", "citation": "filius Joannis, Johannes Vanhouture"}), ([], []))
        self.assertEqual(len(graves({"libelle": "Acte", "citation": "fils de Pierre Lambert"})[0]), 1)
        self.assertEqual(len(graves({"libelle": "Acte", "citation": "fils de Pierre Van Houture"})[0]), 1)

    def test_exemple(self):
        with open(RACINE / "assets/exemple.json", encoding="utf-8") as f:
            self.assertEqual(preuves.controle(json.load(f))[0], [])


if __name__ == "__main__":
    unittest.main()
