import tkinter as tk
from joker import activer_joker
from classement import afficher_classement
from tkinter import ttk
from question import CreerQuestion
from storage import save_data_question

def gui(equipes, question, participations, mes_questions, menu_actions):
    fenetre = tk.Tk()
    fenetre.configure(bg="#f0f0f0")
    fenetre.title("Menu principal")
    fenetre.geometry("700x600")
    fenetre.resizable(False, False)
    titre_font = ("Arial", 22, "bold")
    sous_titre_font = ("Arial", 18, "bold")
    texte_font = ("Arial", 14)
    bouton_font = ("Arial", 14)

    bouton_width = 25

    def vider_fenetre():
        for widget in fenetre.winfo_children():
            widget.destroy()

    def afficher_menu_principal():
        vider_fenetre()
        fenetre.title("Menu principal")
        fenetre.geometry("700x600")

        tk.Label(
            fenetre,text="Menu Principal",font=titre_font,bg="#f0f0f0"
        ).pack(pady=30)
        options = (
            ("Gérer les équipes", afficher_gestion_equipes),
            ("Afficher les équipes existantes", afficher_equipes),
            ("Modifier scores", menu_actions["modifier_points"]),
            ("Question", afficher_quiz),
            ("ajouter question", afficher_ajout_question),
            ("Quitter le jeu", quitter),
        )
        for texte, action in options:
            tk.Button(
                fenetre,text=texte,font=bouton_font,width=bouton_width,command=action
            ).pack(pady=10)

    def afficher_gestion_equipes():
        vider_fenetre()
        fenetre.title("Gestion des équipes")
        fenetre.geometry("500x450")

        tk.Label(
            fenetre,
            text="Gestion des équipes",
            font=titre_font
        ).pack(pady=20)

        tk.Button(
            fenetre,
            text="Créer une équipe",
            font=bouton_font,
            width=25,
            command=lambda: print("Créer une équipe")
        ).pack(pady=8)

        tk.Button(
            fenetre,
            text="Renommer une équipe",
            font=bouton_font,
            width=25,
            command=lambda: print("Renommer une équipe")
        ).pack(pady=8)

        tk.Button(
            fenetre,
            text="Réinitialiser les scores",
            font=bouton_font,
            width=25,
            command=lambda: print("Réinitialiser les scores")
        ).pack(pady=8)

        tk.Button(
            fenetre,
            text="Supprimer une équipe",
            font=bouton_font,
            width=25,
            command=lambda: print("Supprimer une équipe")
        ).pack(pady=8)

        tk.Button(
            fenetre,
            text="Supprimer toutes les équipes",
            font=bouton_font,
            width=25,
            command=lambda: print("Supprimer toutes les équipes")
        ).pack(pady=8)

        tk.Button(
            fenetre,
            text="Retour au menu principal",
            font=bouton_font,
            width=25,
            command=afficher_menu_principal
        ).pack(pady=25)

    def afficher_equipes():
        vider_fenetre()
        fenetre.title("Équipes")

        tk.Label(
            fenetre,
            text="Équipes existantes",
            font=titre_font
        ).pack(pady=20)

        if not equipes:
            tk.Label(
                fenetre,
                text="Aucune équipe n'existe.",
                font=texte_font
            ).pack(pady=20)
        else:
            for equipe in equipes:
                tk.Label(
                    fenetre,
                    text=f"ID : {equipe.id}    |    {equipe.nom}    |    {equipe.scoreTotal} points",
                    font=texte_font,
                    justify="center"
                ).pack(pady=8)

        tk.Button(
            fenetre,
            text="Retour au menu principal",
            font=bouton_font,
            width=25,
            command=afficher_menu_principal
        ).pack(side="bottom",pady=20)

    def afficher_questions():
        vider_fenetre()
        fenetre.title("Questions")
        tk.Label(
            fenetre,text="Choisissez une question",font=sous_titre_font
        ).pack(pady=30)

        liste = [q.question for q in mes_questions]
        choix = ttk.Combobox(fenetre, values=liste, state="readonly", width=80)
        choix.current(0)
        choix.pack(pady=20)

        tk.Button(
            fenetre,
            text="Confirmer",
            font=bouton_font,
            width=bouton_width,
            command=lambda: afficher_question(choix.current()),
        ).pack(pady=15)
        tk.Button(
            fenetre,
            text="Retour au menu principal",
            font=bouton_font,
            width=bouton_width,
            command=afficher_menu_principal,
        ).pack(pady=15)

    def afficher_question(index):
        vider_fenetre()
        fenetre.title("Question")

        tk.Label(fenetre, text=mes_questions[index].question).pack(pady=20)
        tk.Button(
            fenetre,
            text="Afficher la réponse",
            command=lambda: afficher_reponse(index),
        ).pack(pady=15)
        tk.Button(
            fenetre,
            text="Retour",
            command=afficher_questions,
        ).pack(pady=15)

    def afficher_reponse(index):
        vider_fenetre()
        fenetre.title("Réponse")

        tk.Label(
            fenetre,
            text="Réponse : " + mes_questions[index].reponse,
        ).pack(pady=20)
        tk.Button(
            fenetre,
            text="Retour au menu principal",
            command=afficher_menu_principal,
        ).pack(pady=15)

    def afficher_quiz():
        vider_fenetre()
        fenetre.title("Soiré Quiz")
        fenetre.geometry("700x400")

        texte_equipes = "\n".join(f"{e.id} {e.nom}" for e in equipes)
        tk.Label(fenetre, text="Equipe : " + texte_equipes).pack()
        tk.Label(
            fenetre,
            text=(
                "Entrez le numéro de l'équipe qui souhaite utiliser son joker :\n"
                "(Si aucune équipe ne souhaite utiliser son joker, appuyez sur "
                "Continuer sans entrer de numéro.)"
            ),
        ).pack()

        boite = tk.Entry(fenetre)
        boite.pack()
        message = tk.Label(fenetre, text="")
        message.pack()
        classement = tk.Label(fenetre, text=afficher_classement(equipes))
        classement.pack()

        def bouton_joker():
            try:
                num = int(boite.get())
            except ValueError:
                message.config(text="Numéro pas valide!!")
                return

            for equipe in equipes:
                if equipe.id == num:
                    message.config(
                        text=activer_joker(
                            equipe, question, participations[equipe.id]
                        )
                    )
                    classement.config(text=afficher_classement(equipes))
                    return

            message.config(text="Numéro pas valide!!")

        tk.Button(
            fenetre,
            text="Activer joker",
            command=bouton_joker,
        ).pack()
        tk.Button(
            fenetre,
            text="Continuer",
            command=afficher_questions,
        ).pack()
        tk.Button(
            fenetre,
            text="Retour au menu principal",
            command=afficher_menu_principal,
        ).pack(pady=15)

    def afficher_ajout_question():
        vider_fenetre()
        fenetre.title("Ajouter une question")
        fenetre.geometry("700x600")

        tk.Label(fenetre, text="Ajouter une question").pack()
        tk.Label(fenetre, text="Question :").pack()
        Boite_question = tk.Entry(fenetre)
        Boite_question.pack()
        tk.Label(fenetre, text="Réponse : ").pack()
        Boite_reponse = tk.Entry(fenetre)
        Boite_reponse.pack()
        tk.Label(fenetre, text="Difficulté :").pack()

        choix_difi = ttk.Combobox(
            fenetre,
            values=["Dificulté inconnue", "facile", "moyen", "difficile"],
            state="readonly",
            
        )
        choix_difi.current(0)
        choix_difi.pack()

        tk.Button(fenetre, text="Ajouter").pack()
        tk.Button(fenetre, text="Retour a l'acceuil", command=afficher_menu_principal).pack()

    def quitter():
        menu_actions["quitter"]()
        fenetre.destroy()

    fenetre.protocol("WM_DELETE_WINDOW", quitter)
    afficher_menu_principal()
    fenetre.mainloop()
