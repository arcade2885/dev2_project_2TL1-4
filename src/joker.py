
def activer_joker(equipe, question, participation):
    if equipe.jokerUtilise:
        return "Refus du joker. joker déjà utiliser"
    if question.estAffichee:
         return "Refus du joker. question déjà afficher"
    if  question.estPariable:
         return "Refus du joker. question est pariable"

    equipe.utiliserJoker()
    participation.jokerActif = True
    return "Joker accepter et activé"
    

def utiliser_joker(equipes, question, participations):
    choix = input("Activé le joker pour une equipé ? oui/non : ")
    state_jocker = False
    if choix == "oui":
        state_jocker = True
    while choix == "oui":
        nb = 0
        for e in equipes:
            print(nb, e.nom)
            nb = nb + 1

        choixNumeroEquipe = int(input("Choisissez l'équipe qui veut utiliser son joker : "))
        
        if choixNumeroEquipe < 0 or choixNumeroEquipe >= len(equipes):
            print("Numéro invalide veuillez entrer un numéro valide!")

        else:

            equipe = equipes[choixNumeroEquipe]
            participation = participations[choixNumeroEquipe]
            message = activer_joker(equipe, question, participation)
            print(message)

        choix = input("Une autre équipe souhaite utilisé son joker ? oui/non : ")
    return state_jocker
        