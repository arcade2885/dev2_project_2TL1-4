import unittest
import json
import tempfile
from pathlib import Path

from src.storage import load_data_question


class TestLoadDataQuestion(unittest.TestCase):

    def test_fichier_question_inexistant(self):
        fichier = Path("question_inexistant.json")

        resultat = load_data_question(fichier)

        self.assertEqual(resultat, [])

    def test_charger_une_question(self):
        with tempfile.NamedTemporaryFile(mode="w", delete=False) as fichier:
            json.dump(
                {
                    "questions": [
                        {
                            "id": 1,
                            "question": "Quelle est la capitale de la Belgique ?",
                            "reponse": "Bruxelles",
                            "points": 2,
                            "difficulte": "facile"
                        }
                    ]
                },
                fichier
            )

            chemin = Path(fichier.name)

        resultat = load_data_question(chemin)

        self.assertEqual(len(resultat), 1)
        self.assertEqual(
            resultat[0].question,
            "Quelle est la capitale de la Belgique ?"
        )
        self.assertEqual(
            resultat[0].reponse,
            "Bruxelles"
        )


if __name__ == "__main__":
    unittest.main()