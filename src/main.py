from gui import gui 
from equipe import Equipe, CreerEquipe, SameNameError, list_equipes, supp_toutes_equipes, supp_equipe, renommer_equipe
from storage import load_data_equipe, save_data_equipe, save_data_question, load_data_question
from joker import utiliser_joker
from classement import afficher_classement
from question import question,CreerQuestion

class Participation:
    pass
def load_data():
    return load_data_equipe()
def save_data(listEquipes: list):
    save_data_equipe(listEquipes)

mes_equipes = load_data()
mes_questions = load_data_question()

def main():
    participations = {}

    def actualiser_participations():
        participations.clear()
        for equipe in mes_equipes:
            participation = Participation()
            participation.jokerActif = False
            participations[equipe.id] = participation

    def gerer_equipes_depuis_menu():
        gerer_equipes()
        actualiser_participations()

    actualiser_participations()
    menu_actions = {
        "gérer_équipes": gerer_equipes_depuis_menu,
        "afficher_équipes": lambda: list_equipes(mes_equipes),
        "modifier_points": modifier_points,
        "ajouter_question": ajouter_question,
        "quitter": end_game,
    }
    if gui(mes_equipes, question, participations, mes_questions, menu_actions):
        main_terminal()
            
def gerer_equipes():
    while True:
        print("\nGestion des équipes :")
        print("1. Créer une équipe")
        print("2. Renommer une équipe")
        print("3. Réinitialiser les scores")
        print("4. Supprimer une équipe")
        print("5. Supprimer toute les équipes")
        print("6. Retour au menu principal")
        choix = input("Choisissez une option (1-6) : ")

        if choix == "1":
            new_team()

        elif choix == "2":
            renommer_equipe(mes_equipes)
            save_data(mes_equipes)
            
        elif choix == "3":
            reset_scores()

        elif choix == "4":
            if not mes_equipes:
                print("Aucune équipe n'existe.")
                continue
            print("\n")
            for equipe in mes_equipes:
                print(equipe)

            try:
                id_equipe = int(input("Entrez l'ID de l'équipe à supprimer : "))
            except ValueError:
                print("Veuillez entrer un identifiant numérique.")
                continue

            if input("Supprimer cette équipe ? oui/non : ") != "oui":
                continue
            

            supp_equipe(mes_equipes, id_equipe)
            save_data(mes_equipes)
            print("Équipe supprimée.")
            
        elif choix == "5":
            supp_toutes_equipes(mes_equipes)
            save_data(mes_equipes)
        elif choix == "6":
            break
        else:
            print("Option invalide.")
            
def modifier_points():
    while True :
        print("\n1. Ajouter points \n2. Retirer points \n3. Retour au menu principal")
        choix = input("Choisissez une option 1-3: ")
        if choix == "1":
            list_equipes(mes_equipes)
            try:
                choix_equipe =int(input("Choix d'équipe: "))
            except ValueError:
                print('Id non valide')
                continue



            try:
                nbr_point = int(input("\n Point à ajouter: "))
            except ValueError:
                print('Chiffre non valide')
                continue

            if nbr_point <= 0:
                print("Le nombre de points doit être supérieur à 0.")
                continue


            for equipe in mes_equipes:
                    if equipe.id == choix_equipe:
                        equipe.ajouterPoints(nbr_point)
                        print(f"Score de {equipe.nom} mis à jour.")
            save_data(mes_equipes)
        elif choix == "2":
            list_equipes(mes_equipes)
            try:
                choix_equipe =int(input("Choix d'équipe: "))
            except ValueError:
                print('Id non valide')
                continue
            try:
                nbr_point = int(input("\n Point à retirer: "))
            except ValueError:
                print('Chiffre non valide')
                continue

            if nbr_point <= 0:
                print("Le nombre de points doit être supérieur à 0.")
                continue

            
            for equipe in mes_equipes:
                    if equipe.id == choix_equipe:
                        if nbr_point > equipe.scoreTotal:
                            print(f"Impossible de retirer {nbr_point} points : {equipe.nom} n'a que {equipe.scoreTotal} points.")
                        else:
                            equipe.retirerPoints(nbr_point)
                            print(f"Score de {equipe.nom} mis à jour.")
            save_data(mes_equipes)
        elif choix == "3":
            break
        else:
            print("Invalid input")
                  
                           
def ajouter_question():
    question_txt = input("entré la question: ")
    reponse_txt = input("entré la réponse: ")
    if question_txt.strip() == "" or reponse_txt.strip() == "":
        print("Veuillez remplir tous les champs")
        return

    choix = input("Choix de la difficulté : 1. Inconnue  2. Facile  3. Moyenne  4. Difficile : ")
    dificulter = ""
    nombre_de_point = 1

    if choix == "2":
        dificulter = "Facile"

    elif choix == "3":
        dificulter = "Moyenne"
        nombre_de_point = 2


    elif choix == "4":
        dificulter = "Difficile"
        nombre_de_point = 3

    mes_questions.append(CreerQuestion(question_txt, reponse_txt, nombre_de_point, dificulter))
    save_data_question(mes_questions)
    print("Question ajoutée avec succès !")




def add_points(jokers, points_question):
    """
    Pre:mes_equipes contient des objets équipe avec un identifiant et
    une méthode ajouterPoints(). Pour garantir l'ajout de points, l'utilisateur saisit un identifiant numérique correspondant à une équipe
    Post: Si l'identifiant correspond à une équipe, son score augmente de 1 point,
    ou de 2 points si jocker est vrai, puis les équipes sont sauvegardées. Si aucun identifiant ne correspond, aucun score n'est modifié.

    """
    points_donnes = {}
    while True:
        print("Quelle équipes a répondu ?")

        for equipe in mes_equipes:
            if equipe.id in points_donnes:
                text = "Annuler"
            else:
                text = "Ajouter les points"
            print(f"id {equipe.id} : {equipe.nom} ({equipe.scoreTotal} points) : {text}")

        try: 
            choix = int(input("Entrez le ID de l'équipe (0 pour terminer) : "))

        except ValueError:
            print("Entrer un chiffre et pas une lettre")
            continue

        if choix == 0:
            return

        trouvee = False
        for equipe in mes_equipes:
            if equipe.id == choix:
                trouvee = True
                if equipe.id in points_donnes:
                    equipe.retirerPoints(points_donnes[equipe.id])
                    del points_donnes[equipe.id]
                    print(f"Points annulés pour {equipe.nom}.")

                else:
                    points = points_question
                    if equipe.id in jokers:
                        points *= 2
                        equipe.utiliserJoker()
                        jokers.remove(equipe.id)

                    equipe.ajouterPoints(points)
                    points_donnes[equipe.id] = points
                    print(f"\n{points} points ajoutés à l'équipe {equipe.nom}.")
                save_data(mes_equipes)

            if not trouvee:
                print("Aucune équipe n'est lier a cette id")

def reset_scores():
    if input("Remettre tous les scores à 0 ? oui/non : ") != "oui":
        return
    for equipe in mes_equipes:
        equipe.scoreTotal = 0
        equipe.jokerUtilise = False
    save_data(mes_equipes)
    print("Scores réinitialisés pour toutes les équipes.")


def afficherQuestion(listeQuestion):
    """
    Pre: listeQuestion à au moins 1 question
    Post: un numéro est choisi, la question est affiché et le numéro choisi est retourné
    """

    for i in range(len(listeQuestion)):
        print(i + 1, listeQuestion[i].question)
    print("0 Retour au menu principal")


    choix1= -1

    while choix1 < 0 or choix1 > len(listeQuestion):
        try:
            choix1 = int(input("Quelle question voulez vous choisir : "))
        except ValueError:
            choix1 = -1

        if choix1 < 0 or choix1 > len(listeQuestion):
            print("Choix invalide, recommencez.")

    if choix1 != 0:
        print("\nQuestion :", listeQuestion[choix1 - 1].question)

    return choix1

def afficherReponse(choix1,listeQuestion):
    """
    Pre: choix1 est une valeur correcte et listeRéponse contient autant de réponse que ListeQuestion de question
    Post: si oui est sélectionné monter la réponse et si quitter l'est arrêter la fonction
    """
    choix2=""

    while choix2 !="oui":
        print("Voulez-vous afficher la réponse ? oui = afficher la réponse / quitter = retour aux questions")

        choix2 = str(input())

        if choix2 == "oui":
            print("Réponse :",listeQuestion[choix1-1].reponse)
        elif choix2 == "quitter":
            return False
        else:
            print("Et maintenant ?.")
    return True


def quiz():
    if not mes_equipes:
        print("Aucune equipe existe.")
        return

    while True:
        participations = {}
        for e in mes_equipes:
            p = Participation()
            p.jokerActif = False
            participations[e.id] = p


        jokers = utiliser_joker(mes_equipes, question, participations)
        if jokers is None:
            return

        if not mes_questions:
            print("Aucune question n'existe")
            continue


        reponse_affiche = False
        while not reponse_affiche:
            choix = afficherQuestion(mes_questions)

            if choix == 0:
                return
            reponse_affiche = afficherReponse(choix, mes_questions)

        add_points(jokers, mes_questions[choix - 1].points)

        print("1. Prochaine manche")
        print("2. Manche final")
        print("3. Retour au menu")

        deux_choix = input("Choisissez une option (1-3) : ")

        if deux_choix == "1":
            continue

        elif deux_choix == "2":
            print("La manche finale n'est pas encore disponible dans le terminal.")
            return

        else: return
        
        


def new_team():
    try:
        input_nom = input("Entrez le nom de la nouvelle équipe : ")
        if input_nom == "":
            print("Veuillez entrer un nom d'équipe")
            return
        new_team = CreerEquipe(input_nom, mes_equipes)
        mes_equipes.append(new_team)
        save_data(mes_equipes)
        print("Équipe ajoutée avec succès !")
    except SameNameError as e:
        print(e)

def end_game():
    #print("Merci d'avoir joué !")
    save_data(mes_equipes)


def login():
    """
    Pre:
    Post: renvoie "serveur ou gerant" 
    """

    while True:
        choix = input("Utilisateur : \n 1. serveur \n 2. Gerant \n Qui êtes vous ? :" )
        if choix == "1":
            return "serveur"
        if choix == "2":
            if input("Mot de passe :") == "admin":
                return "Gerant"
            print("Mot de passe incorrect!")

    


def main_terminal():
    
    utilisateur = login()
    while True:
        print("\nMenu principal :")
        print("1. Gérer les équipes")
        print("2. Afficher les équipes existantes")
        print("3. Modifier scores")
        print("4. Question")
        if utilisateur == "Gerant":
            print("5. Ajouter une question")
        print("6. Changer d'utilisateur")
        print("7. Quitter le jeu")
        print("8. Version Interface graphique")
        
        input_choice = input("Choisissez une option (1-8) : ")
        if input_choice == "1":
            gerer_equipes()
            
        elif input_choice == "2":
            list_equipes(mes_equipes)
                    
        elif input_choice == "3":
            modifier_points()
        elif input_choice == "4":
            quiz()
        elif input_choice == "5" and utilisateur == "Gerant":
            ajouter_question()
        elif input_choice == "6":
            utilisateur = login()

        elif input_choice == "7":
            end_game()
            break

        elif input_choice == "8":
            main()
            break

if __name__ == "__main__":
    main()
    """
    affichage = input('gui or terminal ? ')
    if affichage == "gui" :main()
    if affichage == "terminal" : main_terminal()
"""