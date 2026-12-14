
import itertools
#from storage import save_data
class SameNameError(Exception):
    pass
class Equipe:
    id = itertools.count(1)
    def __init__(self, nom:str, scoreTotal=0, jokerUtilise=False, equipe_id=None):
        self.id = next(Equipe.id) if equipe_id is None else equipe_id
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

def CreerEquipe(input_nom:str, mes_equipes:list):
    if input_nom in [e.nom for e in mes_equipes]:
        raise SameNameError("Le nom de l'équipe ne peut pas être le même que une équipe existante.")
    New_equipe = Equipe(input_nom)
    print(f"{New_equipe} a été créer")
    return New_equipe

def list_equipes(mes_equipes):
    if not mes_equipes:
        print("\n Aucune équipe n'existe.")
    else:
        print("\n Équipes existantes :")
        for equipe in mes_equipes:


            if equipe.jokerUtilise:
                print(equipe, "- joker utilisé")
            else:
                print(equipe, "- joker disponible")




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
    confirmation = input("Êtes vous sur de vouloir supprimer tout les équipes et leurs donné ? oui/non : ")
    if confirmation == "oui":
        double_confirm = input("Toute les équipes sont entrain d'etre supprimer êtes vous vraiment sur aucun retour en arriere possible")
        if double_confirm == "oui":
            vider_equipes(mes_equipes)
            print("Toute les équipes supprimer")




def vider_equipes(mes_equipes: list):
    mes_equipes.clear()
    Equipe.id = itertools.count(1)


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
            equipe_renommer = input("Entrez le nouveau nom de l'équipe")

            if equipe_renommer == "":
                print("Impossible de renommé une équipe avec rien")
                return

            if equipe_renommer in [eq.nom for eq in mes_equipes]:
                print("Une équipe s'appelle déjà comme cela")
                return

            
            e.nom = equipe_renommer
            print(f"Équipe renommée en {equipe_renommer}.")
            return
    print("Aucune équipe n'a cet id.")
