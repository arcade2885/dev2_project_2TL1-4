import tkinter as tk
from joker import activer_joker
from classement import afficher_classement
from tkinter import ttk
from question import CreerQuestion
from storage import save_data_equipe, save_data_question, load_data_question, load_data_equipe
from team_gui import TeamManagementGUI

def gui(equipes, question, participations, mes_questions, menu_actions):
    nb_jocker_actif = 0
    fenetre = tk.Tk()
    fenetre.configure(bg="#f0f0f0")
    fenetre.title("Menu principal")
    taille_fenetre = "700x600"
    fenetre.geometry(taille_fenetre)
    fenetre.resizable(False, False)
    titre_font = ("Arial", 22, "bold")
    sous_titre_font = ("Arial", 18, "bold")
    texte_font = ("Arial", 14)
    bouton_font = ("Arial", 14)
    bouton_width = 25
    fenetre.option_add("*Font", texte_font)
    style = ttk.Style(fenetre)
    style.theme_use("clam")
    style.configure(".", font=texte_font)
    style.configure("TCombobox", font=texte_font)
    password = "admin"
    utilisateur = None
    quiz_output_window = None
    quiz_output_label = None
    quiz_jokers_label = None
    equipes_joker_actif = []

    def vider_fenetre():
        for widget in fenetre.winfo_children():
            if widget is not quiz_output_window:
                widget.destroy()
        fenetre.geometry(taille_fenetre)

    def afficher_sortie_quiz(texte):
        nonlocal quiz_output_window, quiz_output_label, quiz_jokers_label
        if quiz_output_window is None or not quiz_output_window.winfo_exists():
            quiz_output_window = tk.Toplevel(fenetre)
            quiz_output_window.configure(bg="#f0f0f0")
            quiz_output_window.title("Affichage du quiz")
            quiz_output_window.geometry(taille_fenetre)
            quiz_output_window.resizable(False, False)
            quiz_output_window.transient(fenetre)

            tk.Label(
                quiz_output_window,
                text="Soirée Quiz",
                font=titre_font,
                bg="#f0f0f0",
            ).pack(pady=25)
            quiz_jokers_label = tk.Label(
                quiz_output_window,
                text="",
                font=sous_titre_font,
                bg="#f0f0f0",
                wraplength=620,
            )
            quiz_jokers_label.pack(pady=15)
            quiz_output_label = tk.Label(
                quiz_output_window,
                text="",
                font=texte_font,
                bg="#f0f0f0",
                wraplength=620,
                justify="center",
            )
            quiz_output_label.pack(expand=True, pady=25)

        noms_equipes = ", ".join(equipes_joker_actif) or "personne"
        quiz_jokers_label.config(text=f"Jokers activés par : {noms_equipes}")
        quiz_output_label.config(text=texte)
        quiz_output_window.deiconify()
        quiz_output_window.lift()

    def fermer_sortie_quiz():
        nonlocal quiz_output_window, quiz_output_label, quiz_jokers_label
        if quiz_output_window is not None and quiz_output_window.winfo_exists():
            quiz_output_window.destroy()
        quiz_output_window = None
        quiz_output_label = None
        quiz_jokers_label = None

    def login():
        vider_fenetre()
        fenetre.title("Login")
        fenetre.geometry(taille_fenetre)
        tk.Label(fenetre, text="Login", font=titre_font).pack(pady=30)
        choix_user = ttk.Combobox(
            fenetre,
            values=["serveur", "Gerant"],
            state="readonly",
            width=50
        )
        choix_user.current(0)
        choix_user.pack(pady=10)

        password_frame = tk.Frame(fenetre, bg="#f0f0f0")
        password_frame.pack(pady=10)
        password_label = tk.Label(
            password_frame,
            text="Mot de passe :",
            font=texte_font,
            bg="#f0f0f0",
        )
        password_entry = tk.Entry(password_frame, show="*", font=texte_font)

        def afficher_champ_mot_de_passe(_event=None):
            if choix_user.get() == "Gerant":
                password_label.pack()
                password_entry.pack()
            else:
                password_label.pack_forget()
                password_entry.pack_forget()
                password_entry.delete(0, tk.END)

        choix_user.bind("<<ComboboxSelected>>", afficher_champ_mot_de_passe)

        message = tk.Label(fenetre, text="", font=texte_font, bg="#f0f0f0")
        message.pack(pady=5)

        def valider_login():
            nonlocal utilisateur
            utilisateur_choisi = choix_user.get()
            if utilisateur_choisi == "Gerant" and password_entry.get() != password:
                message.config(text="Mot de passe incorrect.")
                return

            utilisateur = utilisateur_choisi
            afficher_menu_principal()

        tk.Button(
            fenetre,
            text="Login",
            font=bouton_font,
            width=bouton_width,
            command=valider_login,
        ).pack(pady=10)

    def afficher_menu_principal():
        fermer_sortie_quiz()
        vider_fenetre()
        fenetre.title("Menu principal")
        fenetre.geometry(taille_fenetre)

        tk.Label(
            fenetre,text="Menu Principal",font=titre_font,bg="#f0f0f0"
        ).pack(pady=30)
        options = [
            ("Gérer les équipes", afficher_gestion_equipes),
            ("Afficher les équipes existantes", afficher_equipes),
            ("Modifier scores", afficher_modification_scores),
            ("Question", afficher_quiz),
            ("Changer d'utilisateur", login),
            ("Quitter le jeu", quitter),
        ]
        if utilisateur == "Gerant":
            options.insert(-2, ("Ajouter une question", afficher_ajout_question))

        for texte, action in options:
            tk.Button(
                fenetre,text=texte,font=bouton_font,width=bouton_width,command=action
            ).pack(pady=10)

    def afficher_modification_scores():
        vider_fenetre()
        fenetre.title("Modifier les scores")
        fenetre.geometry(taille_fenetre)

        tk.Label(
            fenetre,
            text="Modifier les scores",
            font=titre_font,
            bg="#f0f0f0",
        ).pack(pady=25)

        if not equipes:
            tk.Label(
                fenetre,
                text="Aucune équipe n'existe.",
                font=texte_font,
                bg="#f0f0f0",
            ).pack(pady=20)
            tk.Button(
                fenetre,
                text="Retour au menu principal",
                font=bouton_font,
                width=bouton_width,
                command=afficher_menu_principal,
            ).pack(pady=20)
            return

        choix_equipe = ttk.Combobox(
            fenetre,
            values=[
                f"{equipe.id} - {equipe.nom} ({equipe.scoreTotal} points)"
                for equipe in equipes
            ],
            state="readonly",
            width=50,
        )
        choix_equipe.current(0)
        choix_equipe.pack(pady=10)

        tk.Label(
            fenetre,
            text="Nombre de points :",
            font=texte_font,
            bg="#f0f0f0",
        ).pack(pady=(15, 5))
        entree_points = tk.Entry(fenetre, font=texte_font)
        entree_points.pack()
        message = tk.Label(fenetre, text="", font=texte_font, bg="#f0f0f0")
        message.pack(pady=10)

        def modifier_points(ajouter):
            try:
                points = int(entree_points.get())
            except ValueError:
                message.config(text="Entrez un nombre entier de points.")
                return

            if points <= 0:
                message.config(text="Le nombre de points doit être supérieur à 0.")
                return

            equipe = equipes[choix_equipe.current()]
            if ajouter:
                equipe.ajouterPoints(points)
            else:
                equipe.retirerPoints(points)

            try:
                save_data_equipe(equipes)
            except OSError as erreur:
                message.config(
                    text=f"Score modifié en mémoire, mais sauvegarde impossible : {erreur}"
                )
            else:
                choix_equipe["values"] = [
                    f"{e.id} - {e.nom} ({e.scoreTotal} points)" for e in equipes
                ]
                choix_equipe.current(equipes.index(equipe))
                message.config(text=f"Score de {equipe.nom} mis à jour.")

        tk.Button(
            fenetre,
            text="Ajouter points",
            font=bouton_font,
            width=bouton_width,
            command=lambda: modifier_points(True),
        ).pack(pady=5)
        tk.Button(
            fenetre,
            text="Retirer points",
            font=bouton_font,
            width=bouton_width,
            command=lambda: modifier_points(False),
        ).pack(pady=5)
        tk.Button(
            fenetre,
            text="Retour au menu principal",
            font=bouton_font,
            width=bouton_width,
            command=afficher_menu_principal,
        ).pack(pady=15)

    team_management = TeamManagementGUI(
        fenetre,
        equipes,
        vider_fenetre,
        afficher_menu_principal,
        taille_fenetre,
        titre_font,
        texte_font,
        bouton_font,
        bouton_width,
        save_teams=save_data_equipe,
    )

    def afficher_gestion_equipes():
        team_management.afficher_gestion_equipes()

    def afficher_equipes():
        team_management.afficher_equipes()

    def afficher_questions():
        vider_fenetre()
        fenetre.title("Questions")
        tk.Label(
            fenetre,text="Choisissez une question",font=sous_titre_font
        ).pack(pady=30)

        if not mes_questions:
            tk.Label(
                fenetre,
                text="Aucune question n'est disponible.",
                font=texte_font,
            ).pack(pady=20)
            tk.Button(
                fenetre,
                text="Retour au quiz",
                font=bouton_font,
                width=bouton_width,
                command=afficher_quiz,
            ).pack(pady=15)
            return

        liste = [q.question for q in mes_questions]
        choix = ttk.Combobox(fenetre, values=liste, state="readonly", width=80)
        choix.current(0)
        choix.pack(pady=20)

        tk.Button(
            fenetre,
            text="Choisir la question",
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
        if index < 0:
            return
        vider_fenetre()
        fenetre.title("Question")

        afficher_sortie_quiz("Question :\n\n" + mes_questions[index].question)
        tk.Label(
            fenetre,
            text="La question est affichée dans la fenêtre du quiz.",
            font=texte_font,
        ).pack(pady=20)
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
            text="La réponse est affichée dans la fenêtre du quiz.",
            font=texte_font,
        ).pack(pady=20)
        afficher_sortie_quiz("Réponse :\n\n" + mes_questions[index].reponse)
        tk.Label(
                    fenetre,
                    text="quelle équipe a répondu ?"
                ).pack(pady=20)
                     
        choix_equipe = ttk.Combobox(
            fenetre,
            values=[
                f"{equipe.id} - {equipe.nom} ({equipe.scoreTotal} points)"
                for equipe in equipes
            ],
            state="readonly",
            width=50,
        )
        choix_equipe.current(0)
        choix_equipe.pack(pady=10)
        
        message = tk.Label(fenetre, text="")
        message.pack()
        def ajouter_point(nb_points:int, equipe_index:int):
            try:
                points = int(nb_points)
            except ValueError:
                message.config(text="Entrez un nombre entier de points.")
                return

            if points <= 0:
                message.config(text="Le nombre de points doit être supérieur à 0.")
                return

            if equipe_index < 0:
                message.config(text="Choisissez une équipe.")
                return

            equipe = equipes[equipe_index]
            equipe.ajouterPoints(points)
            afficher_sortie_quiz(
                f"Réponse :\n\n{mes_questions[index].reponse}\n\n"
                f"{points} points ajoutés à l'équipe {equipe.nom}."
            )

            try:
                save_data_equipe(equipes)
            except OSError as erreur:
                message.config(
                    text=f"Score modifié en mémoire, mais sauvegarde impossible : {erreur}"
                )
            else:
                choix_equipe["values"] = [
                    f"{e.id} - {e.nom} ({e.scoreTotal} points)" for e in equipes
                ]
                choix_equipe.current(equipes.index(equipe))
                message.config(text=f"Score de {equipe.nom} mis à jour.")
        points = 2**nb_jocker_actif
        if mes_questions[index].difficulte == "Facile":
            points = points*1
        elif mes_questions[index].difficulte == "Moyenne":
            points = points*2
        elif mes_questions[index].difficulte == "Difficile":
            points = points*3
        tk.Button(
            fenetre,
            text=" ajouter point",
            command=lambda: ajouter_point(points, choix_equipe.current()),
        ).pack(pady=15)

        message = tk.Label(fenetre, text="")
        message.pack()

        
        tk.Button(
            fenetre,
            text="prochaine manche",
            command=afficher_quiz,
        ).pack(pady=15)
        tk.Button(
            fenetre,
            text="Manche finale",
            command=lambda:print("afficher_manche_finale"),
        ).pack(pady=15)
        tk.Button(
            fenetre,
            text="Retour au menu principal",
            command=afficher_menu_principal,
        ).pack(pady=15)

    def afficher_quiz():
        nonlocal nb_jocker_actif
        nb_jocker_actif = 0
        equipes_joker_actif.clear()
        vider_fenetre()
        fenetre.title("Soiré Quiz")
        fenetre.geometry(taille_fenetre)

        if not equipes:
            tk.Label(
                fenetre,
                text="Aucune équipe n'existe.",
                font=texte_font,
                bg="#f0f0f0",
            ).pack(pady=20)
            tk.Button(
                fenetre,
                text="Retour au menu principal",
                font=bouton_font,
                width=bouton_width,
                command=afficher_menu_principal,
            ).pack(pady=20)
            return

        afficher_sortie_quiz("En attente de la question.")

        choix_equipe = ttk.Combobox(
            fenetre,
            values=[
                f"{equipe.id} - {equipe.nom} ({equipe.scoreTotal} points)"
                for equipe in equipes
            ],
            state="readonly",
            width=50,
        )
        choix_equipe.current(0)
        choix_equipe.pack(pady=10)

        message = tk.Label(fenetre, text="")
        message.pack()
        jokers_label = tk.Label(
            fenetre,
            text="Jokers activés par : personne",
            font=texte_font,
        )
        jokers_label.pack(pady=5)
        classement = tk.Label(fenetre, text=afficher_classement(equipes))
        classement.pack()

        def bouton_joker():
            nonlocal nb_jocker_actif
            num = choix_equipe.current()
            if num < 0:
                message.config(text="Choisissez une équipe.")
                return
            if equipes[num].jokerUtilise:
                message.config(text="Le joker a déjà été utilisé pour cette équipe.")
                return
            equipes[num].utiliserJoker()
            nb_jocker_actif += 1
            equipes_joker_actif.append(equipes[num].nom)
            jokers_label.config(
                text="Jokers activés par : " + ", ".join(equipes_joker_actif)
            )
            message.config(text=f"Joker activé pour l'équipe {equipes[num].nom}.")
            afficher_sortie_quiz("En attente de la question.")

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
        fenetre.geometry(taille_fenetre)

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
            values=["Difficulté inconnue", "Facile", "Moyenne", "Difficile"],
            state="readonly",
            
        )
        choix_difi.current(0)
        choix_difi.pack()
        def ajouter_question():
            question_text = Boite_question.get()
            reponse_text = Boite_reponse.get()
            difficulte = choix_difi.get()
            if difficulte == "Difficulté inconnue":
                difficulte = ""
                points = 1
            if not question_text or not reponse_text:
                tk.Label(fenetre, text="Veuillez remplir tous les champs.").pack()
                return
            if difficulte == "Facile":
                points = 1
            if difficulte == "Moyenne":
                points = 2
            if difficulte == "Difficile":
                points = 3
            nouvelle_question = CreerQuestion(question_text, reponse_text,points, difficulte)

            mes_questions.append(nouvelle_question)

            try:
                save_data_question(mes_questions)
            except OSError as erreur:
                tk.Label(
                    fenetre,
                    text=f"Question ajoutée en mémoire, mais sauvegarde impossible : {erreur}",
                ).pack()
            else:
                tk.Label(fenetre, text="Question ajoutée avec succès !").pack()
        
        tk.Button(fenetre, text="Ajouter", command=ajouter_question).pack()
        tk.Button(fenetre, text="Retour à l'accueil", command=afficher_menu_principal).pack()
                
    def quitter():
        menu_actions["quitter"]()
        fenetre.destroy()

    fenetre.protocol("WM_DELETE_WINDOW", quitter)
    login()
    fenetre.mainloop()
