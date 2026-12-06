import tkinter as tk
from tkinter import ttk
from question import CreerQuestion
from storage import save_data_equipe, save_data_question
from team_gui import TeamManagementGUI
from quiz_gui import QuizGUI

def gui(equipes, question, participations, mes_questions, menu_actions):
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

    def vider_fenetre():
        for widget in fenetre.winfo_children():
            if not isinstance(widget, tk.Toplevel):
                widget.destroy()
        fenetre.geometry(taille_fenetre)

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
        quiz_interface.fermer_sortie_quiz()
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

    quiz_interface = QuizGUI(
        fenetre,
        equipes,
        mes_questions,
        vider_fenetre,
        afficher_menu_principal,
        taille_fenetre,
        titre_font,
        sous_titre_font,
        texte_font,
        bouton_font,
        bouton_width,
        save_teams=save_data_equipe,
    )

    def afficher_quiz():
        quiz_interface.afficher_quiz()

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
