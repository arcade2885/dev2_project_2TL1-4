import unittest
import tempfile
import json
from pathlib import Path

from src.storage import save_data_question
from src.question import question


class TestSaveDataQuestion(unittest.TestCase):

    def test_sauvegarder_liste_vide(self):

        fichier = Path(tempfile.mktemp())

        save_data_question([], fichier)

        with open(fichier, "r", encoding="utf-8") as f:
            contenu = json.load(f)

        self.assertEqual(
            contenu["questions"],
            []
        )

    def test_sauvegarder_question(self):

        fichier = Path(tempfile.mktemp())

        q = question(
            "Combien font 2+2 ?",
            "4",
            1,
            "facile"
        )

        save_data_question([q], fichier)

        with open(fichier, "r", encoding="utf-8") as f:
            contenu = json.load(f)

        self.assertEqual(
            len(contenu["questions"]),
            1
        )

        self.assertEqual(
            contenu["questions"][0]["question"],
            "Combien font 2+2 ?"
        )


if __name__ == "__main__":
    unittest.main()