import unittest
import json
import tempfile
from pathlib import Path

from src.storage import load_data_equipe


class TestLoadDataEquipe(unittest.TestCase):

    def test_fichier_equipe_inexistant(self):

        fichier = Path("equipe_inexistante.json")

        resultat = load_data_equipe(fichier)

        self.assertEqual(resultat, [])


    def test_charger_une_equipe(self):

        with tempfile.NamedTemporaryFile(mode="w", delete=False) as fichier:

            json.dump(
                {
                    "equipes": [
                        {
                            "id": 1,
                            "nom": "Les Champions",
                            "scoreTotal": 0,
                            "jokerUtilise": False
                        }
                    ]
                },
                fichier
            )

            chemin = Path(fichier.name)


        resultat = load_data_equipe(chemin)


        self.assertEqual(
            len(resultat),
            1
        )

        self.assertEqual(
            resultat[0].nom,
            "Les Champions"
        )

        self.assertEqual(
            resultat[0].scoreTotal,
            0
        )


if __name__ == "__main__":
    unittest.main()