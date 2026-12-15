
def activer_joker(equipe, question, participation):
    if equipe.jokerUtilise:
        return "Refus du joker. joker déjà utiliser"
   

    participation.jokerActif = True
    return "Joker accepter et activé"
    

def utiliser_joker(equipes, question, participations):
    # choix = input("Activé le joker pour une equipé ? oui/non : ")
    # state_jocker = False
    # if choix == "oui":
        # state_jocker = True

    """
    pre: 
    post:
    """

    jokers = []
    while True:
        print("Jokers :")

        for i in range(len(equipes)):
            equipe = equipes[i]

            if equipe.jokerUtilise:
                text = "Joker utilisé"

            elif equipe.id in jokers:
                text = "Desactiver"

            else:
                text = "Activer"

            print(equipe.id, equipe.nom, " ", text)

        noms = []
        for equipe in equipes:
            if equipe.id in jokers:
                noms.append(equipe.nom)

        if noms:
            print("Jokers activés par :", ", ".join(noms))

        else:
            print("Jokers activés par : personne")


        print("C. Commencer la manche")
        print("R. Retour au menu principal")
        choix = input("Numéro de l'équipe, C ou R : ")

        if choix == "c" or choix == "C":
            return jokers
        if choix == "R" or choix == "r":
            return None

        equipe_choisie = None
        for equipe in equipes:
            if str(equipe.id) == choix:
                equipe_choisie = equipe

        if equipe_choisie is None:
            print("Numéro pas valide veuillez entrer un numéro valide!")

        else:
            if equipe_choisie.id in jokers:
                jokers.remove(equipe_choisie.id)
                participations[equipe_choisie.id].jokerActif = False

            else:
                mess = activer_joker(equipe_choisie, question, participations[equipe_choisie.id])
                print(mess)

                if mess == "Joker accepter et activé":
                    jokers.append(equipe_choisie.id)