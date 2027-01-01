"""Lancer :  python3 -m unittest discover tests"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from build_officiel import reprendre  # noqa: E402


def fiches(n, **champs):
    return [{"id": str(i), "adresse": "1 rue A", "tels": ["01"], "mails": ["a@b.fr"],
             "site": "", "horaires": [], **champs} for i in range(n)]


class Reprendre(unittest.TestCase):
    def test_perte_massive_reprise(self):
        neuves = fiches(20, adresse="", mails=[])
        self.assertEqual(reprendre(neuves, fiches(20)), {"adresse": 20, "mails": 20})
        self.assertTrue(all(f["adresse"] == "1 rue A" and f["mails"] for f in neuves))

    def test_suppression_isolee_respectee(self):
        neuves = fiches(20)
        neuves[0]["mails"] = []
        self.assertEqual(reprendre(neuves, fiches(20)), {})
        self.assertEqual(neuves[0]["mails"], [])

    def test_valeur_nouvelle_prioritaire(self):
        neuves = fiches(20, adresse="")
        neuves[0]["adresse"] = "2 rue B"
        reprendre(neuves, fiches(20))
        self.assertEqual(neuves[0]["adresse"], "2 rue B")

    def test_source_tronquee_refusee(self):
        with self.assertRaises(SystemExit):
            reprendre(fiches(10), fiches(20))

    def test_premiere_generation(self):
        self.assertEqual(reprendre(fiches(3), []), {})


if __name__ == "__main__":
    unittest.main()
