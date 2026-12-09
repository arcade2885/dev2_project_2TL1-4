import tkinter as tk
from tkinter import ttk

if __package__:
    from .classement import afficher_classement
    from .storage import save_data_equipe
else:
    from classement import afficher_classement
    from storage import save_data_equipe


class QuizGUI:
    def __init__(
        self,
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
    ):
        self.fenetre = fenetre
        self.equipes = equipes
        self.mes_questions = mes_questions
        self.vider_fenetre = vider_fenetre
        self.afficher_menu_principal = afficher_menu_principal
        self.taille_fenetre = taille_fenetre
        self.titre_font = titre_font
        self.sous_titre_font = sous_titre_font
        self.texte_font = texte_font
        self.bouton_font = bouton_font
        self.bouton_width = bouton_width
        self.save_teams = save_teams
        self.equipes_joker_actif = []
        self.equipes_joker_actif_ids = set()
        self.quiz_output_window = None
        self.quiz_output_label = None
        self.quiz_jokers_label = None
        self.jokers_actifs = {}

        for equipe in self.equipes:
            self.jokers_actifs[equipe.id] = False

    def afficher_sortie_quiz(self, texte):
        if (
            self.quiz_output_window is None
            or not self.quiz_output_window.winfo_exists()
        ):
            self.quiz_output_window = tk.Toplevel(self.fenetre)
            self.quiz_output_window.configure(bg="#f0f0f0")
            self.quiz_output_window.title("Affichage du quiz")
            self.quiz_output_window.geometry(self.taille_fenetre)
            self.quiz_output_window.resizable(False, False)
            self.quiz_output_window.transient(self.fenetre)

            tk.Label(
                self.quiz_output_window,
                text="Soirée Quiz",
                font=self.titre_font,
                bg="#f0f0f0",
            ).pack(pady=25)
            self.quiz_jokers_label = tk.Label(
                self.quiz_output_window,
                text="",
                font=self.sous_titre_font,
                bg="#f0f0f0",
                wraplength=620,
            )
            self.quiz_jokers_label.pack(pady=15)
            self.quiz_output_label = tk.Label(
                self.quiz_output_window,
                text="",
                font=self.texte_font,
                bg="#f0f0f0",
                wraplength=620,
                justify="center",
            )
            self.quiz_output_label.pack(expand=True, pady=25)

        noms_equipes = ", ".join(self.equipes_joker_actif) or "personne"
        self.quiz_jokers_label.config(
            text=f"Jokers activés par : {noms_equipes}"
        )
        self.quiz_output_label.config(text=texte)
        self.quiz_output_window.deiconify()
        self.quiz_output_window.lift()

    def fermer_sortie_quiz(self):
        if (
            self.quiz_output_window is not None
            and self.quiz_output_window.winfo_exists()
        ):
            self.quiz_output_window.destroy()
        self.quiz_output_window = None
        self.quiz_output_label = None
        self.quiz_jokers_label = None

    def afficher_quiz(self):
        self.equipes_joker_actif.clear()
        self.equipes_joker_actif_ids.clear()
        self.vider_fenetre()
        self.fenetre.title("Soiré Quiz")
        self.fenetre.geometry(self.taille_fenetre)

        if not self.equipes:
            tk.Label(
                self.fenetre,
                text="Aucune équipe n'existe.",
                font=self.texte_font,
                bg="#f0f0f0",
            ).pack(pady=20)
            tk.Button(
                self.fenetre,
                text="Retour au menu principal",
                font=self.bouton_font,
                width=self.bouton_width,
                command=self.afficher_menu_principal,
            ).pack(pady=20)
            return

        self.afficher_sortie_quiz("En attente de la question.")

        choix_equipe = ttk.Combobox(
            self.fenetre,
            values=[
                f"{equipe.id} - {equipe.nom} ({equipe.scoreTotal} points)"
                for equipe in self.equipes
            ],
            state="readonly",
            width=50,
        )
        choix_equipe.current(0)
        choix_equipe.pack(pady=10)

        message = tk.Label(self.fenetre, text="")
        message.pack()
        jokers_label = tk.Label(
            self.fenetre,
            text="Jokers activés par : personne",
            font=self.texte_font,
        )
        jokers_label.pack(pady=5)
        tk.Label(
            self.fenetre,
            text=afficher_classement(self.equipes),
        ).pack()

        def bouton_joker():
            num = choix_equipe.current()
            if num < 0:
                message.config(text="Choisissez une équipe.")
                return
            if self.equipes[num].jokerUtilise:
                message.config(
                    text="Le joker a déjà été utilisé pour cette équipe."
                )
                return

            equipe = self.equipes[num]
            equipe.utiliserJoker()
            self.equipes_joker_actif.append(equipe.nom)
            self.equipes_joker_actif_ids.add(equipe.id)
            jokers_label.config(
                text="Jokers activés par : "
                + ", ".join(self.equipes_joker_actif)
            )
            message.config(text=f"Joker activé pour l'équipe {equipe.nom}.")
            self.afficher_sortie_quiz("En attente de la question.")

        for equipe in self.equipes:
            ligne = tk.Frame(self.fenetre)
            ligne.pack(pady=5)

            tk.Label(
                ligne,
                text=f"{equipe.nom} ({equipe.scoreTotal} pts)",
                width=25,
                anchor="w"
            ).pack(side="left")

            bouton = tk.Button(
                ligne,
                text="Activer",
                width=12
            )

            bouton.config(
                command=lambda e=equipe, b=bouton: changer_joker(e, b)
            )

            bouton.pack(side="left", padx=10)
        tk.Button(
            self.fenetre,
            text="Continuer",
            command=self.afficher_questions,
        ).pack()
        tk.Button(
            self.fenetre,
            text="Retour au menu principal",
            command=self.afficher_menu_principal,
        ).pack(pady=15)

    def afficher_questions(self):
        self.vider_fenetre()
        self.fenetre.title("Questions")
        tk.Label(
            self.fenetre,
            text="Choisissez une question",
            font=self.sous_titre_font,
        ).pack(pady=30)

        if not self.mes_questions:
            tk.Label(
                self.fenetre,
                text="Aucune question n'est disponible.",
                font=self.texte_font,
            ).pack(pady=20)
            tk.Button(
                self.fenetre,
                text="Retour au quiz",
                font=self.bouton_font,
                width=self.bouton_width,
                command=self.afficher_quiz,
            ).pack(pady=15)
            return

        choix = ttk.Combobox(
            self.fenetre,
            values=[q.question for q in self.mes_questions],
            state="readonly",
            width=80,
        )
        choix.current(0)
        choix.pack(pady=20)
        tk.Button(
            self.fenetre,
            text="Choisir la question",
            font=self.bouton_font,
            width=self.bouton_width,
            command=lambda: self.afficher_question(choix.current()),
        ).pack(pady=15)
        tk.Button(
            self.fenetre,
            text="Retour au menu principal",
            font=self.bouton_font,
            width=self.bouton_width,
            command=self.afficher_menu_principal,
        ).pack(pady=15)

    def afficher_question(self, index):
        if index < 0:
            return
        self.vider_fenetre()
        self.fenetre.title("Question")

        self.afficher_sortie_quiz(
            "Question :\n\n" + self.mes_questions[index].question
        )
        tk.Label(
            self.fenetre,
            text="La question est affichée dans la fenêtre du quiz.",
            font=self.texte_font,
        ).pack(pady=20)
        tk.Button(
            self.fenetre,
            text="Afficher la réponse",
            command=lambda: self.afficher_reponse(index),
        ).pack(pady=15)
        tk.Button(
            self.fenetre,
            text="Retour",
            command=self.afficher_questions,
        ).pack(pady=15)

    def afficher_reponse(self, index):
        self.vider_fenetre()
        self.fenetre.title("Réponse")

        tk.Label(
            self.fenetre,
            text="La réponse est affichée dans la fenêtre du quiz.",
            font=self.texte_font,
        ).pack(pady=20)
        self.afficher_sortie_quiz(
            "Réponse :\n\n" + self.mes_questions[index].reponse
        )
        tk.Label(
            self.fenetre,
            text="quelle équipe a répondu ?",
        ).pack(pady=20)
        choix_equipe = ttk.Combobox(
            self.fenetre,
            values=[
                f"{equipe.id} - {equipe.nom} ({equipe.scoreTotal} points)"
                for equipe in self.equipes
            ],
            state="readonly",
            width=50,
        )
        choix_equipe.current(0)
        choix_equipe.pack(pady=10)

        message = tk.Label(self.fenetre, text="")
        message.pack()

        def ajouter_point(nb_points: int, equipe_index: int):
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

            equipe = self.equipes[equipe_index]
            if equipe.id in self.equipes_joker_actif_ids:
                points *= 2
            equipe.ajouterPoints(points)
            self.afficher_sortie_quiz(
                f"Réponse :\n\n{self.mes_questions[index].reponse}\n\n"
                f"{points} points ajoutés à l'équipe {equipe.nom}."
            )

            try:
                self.save_teams(self.equipes)
            except OSError as erreur:
                message.config(
                    text=(
                        "Score modifié en mémoire, mais sauvegarde impossible : "
                        f"{erreur}"
                    )
                )
            else:
                choix_equipe["values"] = [
                    f"{e.id} - {e.nom} ({e.scoreTotal} points)"
                    for e in self.equipes
                ]
                choix_equipe.current(self.equipes.index(equipe))
                message.config(text=f"Score de {equipe.nom} mis à jour.")

        points = 1
        if self.mes_questions[index].difficulte == "Moyenne":
            points = 2
        elif self.mes_questions[index].difficulte == "Difficile":
            points = 3

        tk.Button(
            self.fenetre,
            text=" ajouter point",
            command=lambda: ajouter_point(points, choix_equipe.current()),
        ).pack(pady=15)
        message = tk.Label(self.fenetre, text="")
        message.pack()
        tk.Button(
            self.fenetre,
            text="prochaine manche",
            command=self.afficher_quiz,
        ).pack(pady=15)
        tk.Button(
            self.fenetre,
            text="Manche finale",
            command=lambda: print("afficher_manche_finale"),
        ).pack(pady=15)
        tk.Button(
            self.fenetre,
            text="Retour au menu principal",
            command=self.afficher_menu_principal,
        ).pack(pady=15)

        def changer_joker(equipe, bouton):
            if self.jokers_actifs[equipe.id]:
                self.jokers_actifs[equipe.id] = False
                bouton.config(text="Activer")
            else:
                self.jokers_actifs[equipe.id] = True
                bouton.config(text="Désactiver")
