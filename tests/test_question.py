import unittest
from  src.question import question, CreerQuestion



class TestQuestion(unittest.TestCase):
    
    
    def creer_question_test(self):

        quest = CreerQuestion("Capital de l'australie ?", "Canberra", 2)

        self.assertEqual(quest.question, "Capital de l'australie ?")
        self.assertEqual(quest.reponse, "Canberra")
        self.assertEqual(quest.points, 2)

    

    def dificulter_a_vide_test(self):
        quest = CreerQuestion("Capital de l'australie ?", "Canberra", 2)

        self.assertEqual(quest.difficulte, "")


    def changer_les_point_test(self):

        quest = CreerQuestion("Capital de l'australie ?", "Canberra", 2)
        quest.points = 3
        
        self.assertEqual(quest.points, 3)



if __name__ == "__main__":
    unittest.main()