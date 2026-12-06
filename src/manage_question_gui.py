import tkinter as tk
from tkinter import ttk

if __package__:
    from .question import CreerQuestion
    from .storage import save_data_question
else:
    from question import CreerQuestion
    from storage import save_data_question


class ManageQuestionGUI:
    def __init__(
        self,
        fenetre,
        mes_questions,
        vider_fenetre,
        afficher_menu_principal,
        taille_fenetre,
        titre_font,
        texte_font,
        bouton_font,
        bouton_width,
        save_questions=save_data_question,
    ):
        self.fenetre = fenetre
        self.mes_questions = mes_questions
        self.vider_fenetre = vider_fenetre
        self.afficher_menu_principal = afficher_menu_principal
        self.taille_fenetre = taille_fenetre
        self.titre_font = titre_font
        self.texte_font = texte_font
        self.bouton_font = bouton_font
        self.bouton_width = bouton_width
        self.save_questions = save_questions

    def afficher_ajout_question(self):
        self.vider_fenetre()
        self.fenetre.title("Ajouter une question")
        self.fenetre.geometry(self.taille_fenetre)

        tk.Label(
            self.fenetre,
            text="Ajouter une question",
            font=self.titre_font,
        ).pack(pady=20)
        tk.Label(self.fenetre, text="Question :", font=self.texte_font).pack()
        boite_question = tk.Entry(self.fenetre)
        boite_question.pack()
        tk.Label(self.fenetre, text="Réponse :", font=self.texte_font).pack()
        boite_reponse = tk.Entry(self.fenetre)
        boite_reponse.pack()
        tk.Label(self.fenetre, text="Difficulté :", font=self.texte_font).pack()

        choix_difficulte = ttk.Combobox(
            self.fenetre,
            values=["Difficulté inconnue", "Facile", "Moyenne", "Difficile"],
            state="readonly",
        )
        choix_difficulte.current(0)
        choix_difficulte.pack()
        message = tk.Label(self.fenetre, text="", font=self.texte_font)
        message.pack(pady=8)

        def ajouter_question():
            question_texte = boite_question.get()
            reponse_texte = boite_reponse.get()
            question_texte = question_texte.strip()
            reponse_texte = reponse_texte.strip()
            if not question_texte or not reponse_texte:
                message.config(text="Veuillez remplir tous les champs.")
                return

            difficulte = choix_difficulte.get()
            points_par_difficulte = {
                "Difficulté inconnue": 1,
                "Facile": 1,
                "Moyenne": 2,
                "Difficile": 3,
            }
            points = points_par_difficulte[difficulte]
            if difficulte == "Difficulté inconnue":
                difficulte = ""

            nouvelle_question = CreerQuestion(
                question_texte,
                reponse_texte,
                points,
                difficulte,
            )
            self.mes_questions.append(nouvelle_question)

            try:
                self.save_questions(self.mes_questions)
            except OSError as erreur:
                message.config(
                    text=(
                        "Question ajoutée en mémoire, mais sauvegarde impossible : "
                        f"{erreur}"
                    )
                )
            else:
                message.config(text="Question ajoutée avec succès !")

        tk.Button(
            self.fenetre,
            text="Ajouter",
            font=self.bouton_font,
            width=self.bouton_width,
            command=ajouter_question,
        ).pack(pady=10)
        tk.Button(
            self.fenetre,
            text="Retour à l'accueil",
            font=self.bouton_font,
            width=self.bouton_width,
            command=self.afficher_menu_principal,
        ).pack(pady=10)
