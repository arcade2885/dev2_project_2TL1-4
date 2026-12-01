
import itertools
#from storage import save_data
class SameNameError(Exception):
    pass
class Equipe:
    id = itertools.count(1)
    def __init__(self, nom:str, scoreTotal=0, jokerUtilise=False, equipe_id=None):
        self.id = next(Equipe.id) if equipe_id is None else equipe_id
        #if nom is in SoireeQuiz:
            #raise SameNameError("Ce nom d'équipe exsite déja")
        self.nom = nom
        self.scoreTotal = scoreTotal
        self.jokerUtilise = jokerUtilise
    def ajouterPoints(self, points=1):
        self.scoreTotal += points
    def retirerPoints(self, points=1):
        self.scoreTotal -= points
    def utiliserJoker(self):
        self.jokerUtilise = True
    def __str__(self):
        return f"L'équipe {self.nom} à l'id {self.id} à {self.scoreTotal} points"
    
    def to_dict(self):
        return {
            "id": self.id,
            "nom": self.nom,
            "scoreTotal": self.scoreTotal,
            "jokerUtilise": self.jokerUtilise
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            equipe_id=data.get("id"),
            nom=data.get("nom"),
            scoreTotal=data.get("scoreTotal", 0),
            jokerUtilise=data.get("jokerUtilise", False)
        )

def CreerEquipe():
    a = input("Introduit le nom de l'équipe: ")
    New_equipe = Equipe(a)
    print(f"{New_equipe} a ete creer")
    return New_equipe
'''
def main():
    a = Equipe("A")
    b = Equipe("B")
    test = Equipe('test')
    print(a.nom)
    print(a.id)
    print(a.scoreTotal)
    print(a.ajouterPoints(3))
    print(a.ajouterPoints())
    print(a.retirerPoints(2))
    print(a.scoreTotal)
    print(a.jokerUtilise)
    print(b.nom)
    print(b.id)
    print(a)
    CreerEquipe()
    save_data([a,b])

if __name__ == "__main__":
    main()
'''

def list_equipes(mes_equipes):
    if not mes_equipes:
        print("\n Aucune équipe n'existe.")
    else:
        print("\n Équipes existantes :")
        for equipe in mes_equipes:
            print(equipe)




def supp_equipe(mes_equipes:list,Id_equipe:int)->list:
    """Supprime l'équipe dont l'identifiant est Id_equipe.

    Pre : mes_equipes contient des objets Equipe ayant un attribut id.
    Post : l'équipe correspondante est retirée de mes_equipes. Si aucun
    identifiant ne correspond, la liste reste inchangée.
    """
    for equipe in mes_equipes:
        if equipe.id == Id_equipe:
            mes_equipes.remove(equipe)
            return mes_equipes

    return mes_equipes




def supp_toutes_equipes(mes_equipes):
    confirmation = input("Etes vous sur de vouloir supprimer tout les equipe et leurs donné ? oui/non : ")
    if confirmation == "oui":
        double_confirm = input("Toute les equipe sont entrain d'etre supprimer etes vous vraiment sur aucun retour en arriere possible")
        if double_confirm == "oui":
            mes_equipes.clear()
            Equipe.id = itertools.count(1)  # reset les id aussi pour repartir de 1
            print("Toute les equipe supprimer")


def renommer_equipe(mes_equipes):

    list_equipes(mes_equipes)

    if not mes_equipes:
        return
    try:
        id_equipe = int(input("Entrer od de l'équipe a renommé"))
    except ValueError:
        print("Entrez un chiffre")
        return


    for e in mes_equipes:

        if e.id == id_equipe:
            equipe_renommer = input("Entrez le nouveau nom de l'equipe")

            if equipe_renommer == "":
                print("Impossible de renommé une quipe avec rien")
                return
            
            e.nom = equipe_renommer
            return




            
