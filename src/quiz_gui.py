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
        self.boutons_joker = {}
        self.equipes_joker_actif = []
        self.equipes_joker_actif_ids = set()
        self.quiz_output_window = None
        self.quiz_output_label = None
        self.quiz_jokers_label = None
        self.jokers_actifs = {}
        self.points_ajoutes = {}
        self.equipes_departage_label = None
        self.finalistes = []
        self.question_finale = None
        self.touche_reponse_active = False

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
            self.quiz_output_window.protocol(
                "WM_DELETE_WINDOW",
                self.fermer_sortie_quiz,
            )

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
                justify="center"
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

            self.equipes_departage_label = tk.Label(
                self.quiz_output_window,
                text="",
                font=self.texte_font,
                bg="#f0f0f0",
            )
            self.equipes_departage_label.pack(pady=10)

        noms_equipes = ", ".join(self.equipes_joker_actif) or "personne"
        self.quiz_jokers_label.config(
            text=f"Jokers activés par : {noms_equipes}"
        )
        self.quiz_output_label.config(text=texte)
        self.quiz_output_window.deiconify()
        self.quiz_output_window.lift()
        self.quiz_output_window.focus_force()

    def fermer_sortie_quiz(self):
        if (
            self.quiz_output_window is not None
            and self.quiz_output_window.winfo_exists()
        ):
            self.quiz_output_window.destroy()
        self.quiz_output_window = None
        self.quiz_output_label = None
        self.quiz_jokers_label = None
        self.equipes_departage_label = None

    def changer_joker(self, equipe, bouton, jokers_label):
        if self.jokers_actifs[equipe.id]:
            self.jokers_actifs[equipe.id] = False
            bouton.config(text="Activer")

            if equipe.id in self.equipes_joker_actif_ids:
                self.equipes_joker_actif_ids.remove(equipe.id)

            if equipe.nom in self.equipes_joker_actif:
                self.equipes_joker_actif.remove(equipe.nom)

        else:
            if equipe.jokerUtilise:
                return

            self.jokers_actifs[equipe.id] = True
            bouton.config(text="Désactiver")

            self.equipes_joker_actif_ids.add(equipe.id)
            self.equipes_joker_actif.append(equipe.nom)

        texte = ", ".join(self.equipes_joker_actif)
        if texte == "":
            texte = "personne"

        jokers_label.config(
            text="Jokers activés par : " + texte
        )

        self.afficher_sortie_quiz("En attente de la question.")

    def afficher_quiz(self):
        self.reinitialiser_jokers_manche()
        self.boutons_joker.clear()
        self.vider_fenetre()
        self.fenetre.title("Soiré Quiz")
        self.fenetre.geometry(self.taille_fenetre)

        if (
            self.equipes_departage_label is not None
            and self.equipes_departage_label.winfo_exists()
        ):
            self.equipes_departage_label.config(text="")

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

        tk.Label(
            self.fenetre,
            text="Jokers",
            font=self.sous_titre_font,
        ).pack(pady=15)

        jokers_label = tk.Label(
            self.fenetre,
            text="Jokers activés par : personne",
            font=self.texte_font,
        )
        jokers_label.pack(pady=5)

        for equipe in self.equipes:
            ligne = tk.Frame(self.fenetre)
            ligne.pack(pady=5)

            tk.Label(
                ligne,
                text=f"{equipe.nom}",
                width=15,
                anchor="w",
            ).pack(side="left")

            if equipe.jokerUtilise:
                texte = "Joker utilisé"
                etat = "disabled"
            else:
                texte = "Désactiver" if self.jokers_actifs[equipe.id] else "Activer"
                etat = "normal"

            bouton = tk.Button(
                ligne,
                text=texte,
                width=12,
                state=etat
            )

            self.boutons_joker[equipe.id] = bouton

            bouton.config(
                command=lambda e=equipe, b=bouton:
                self.changer_joker(e, b, jokers_label)
            )

            bouton.pack(side="left", padx=5)

        tk.Button(
            self.fenetre,
            text="Commencer la manche",
            font=self.bouton_font,
            width=self.bouton_width,
            command=self.afficher_questions,
        ).pack(pady=20)

        tk.Button(
            self.fenetre,
            text="Retour au menu principal",
            font=self.bouton_font,
            width=self.bouton_width,
            command=self.afficher_menu_principal,
        ).pack(pady=10)

    def reinitialiser_jokers_manche(self):
        self.equipes_joker_actif.clear()
        self.equipes_joker_actif_ids.clear()
        for equipe in self.equipes:
            self.jokers_actifs[equipe.id] = False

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

        message = tk.Label(self.fenetre, text="")
        message.pack()

        def changer_points(equipe, bouton, label, points):

            if not self.points_donnes[equipe.id]:

                points_a_ajouter = points

                if self.jokers_actifs[equipe.id]:
                    points_a_ajouter *= 2

                    self.jokers_actifs[equipe.id] = False
                    self.equipes_joker_actif_ids.discard(equipe.id)

                    if equipe.nom in self.equipes_joker_actif:
                        self.equipes_joker_actif.remove(equipe.nom)

                    equipe.jokerUtilise = True

                    if equipe.id in self.boutons_joker:
                        try:
                            self.boutons_joker[equipe.id].config(
                                text="Joker utilisé",
                                state="disabled"
                            )
                        except tk.TclError:
                            pass

                equipe.ajouterPoints(points_a_ajouter)
                self.points_ajoutes[equipe.id] = points_a_ajouter

                self.points_donnes[equipe.id] = True
                bouton.config(text="Annuler")

                self.afficher_sortie_quiz(
                    f"{points_a_ajouter} points ajoutés à l'équipe {equipe.nom}."
                )

            else:
                equipe.retirerPoints(self.points_ajoutes[equipe.id])

                self.points_donnes[equipe.id] = False
                bouton.config(text="Ajouter les points")

            label.config(
                text=f"{equipe.nom} ({equipe.scoreTotal} points)"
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
                message.config(text=f"Score de {equipe.nom} mis à jour.")

        points = 1
        if self.mes_questions[index].difficulte == "Moyenne":
            points = 2
        elif self.mes_questions[index].difficulte == "Difficile":
            points = 3

        self.points_donnes = {}

        for equipe in self.equipes:
            self.points_donnes[equipe.id] = False

            ligne = tk.Frame(self.fenetre)
            ligne.pack(pady=5)

            label = tk.Label(
                ligne,
                text=f"{equipe.nom} ({equipe.scoreTotal} points)",
                width=30,
                anchor="w"
            )
            label.pack(side="left")
            bouton = tk.Button(
                ligne,
                text="Ajouter les points",
                width=15
            )

            bouton.config(
                command=lambda e=equipe, b=bouton, l=label:
                changer_points(e, b, l, points)
            )

            bouton.pack(side="left")

        tk.Button(
            self.fenetre,
            text="prochaine manche",
            command=self.afficher_quiz,
        ).pack(pady=15)
        tk.Button(
            self.fenetre,
            text="Manche finale",
            command=self.afficher_manche_finale,
        ).pack(pady=15)
        tk.Button(
            self.fenetre,
            text="Retour au menu principal",
            command=self.afficher_menu_principal,
        ).pack(pady=15)

    def afficher_manche_finale(self):
        classement = sorted(
            [equipe for equipe in self.equipes if equipe.scoreTotal > 0],
            key=lambda equipe: equipe.scoreTotal,
            reverse=True
        )

        if len(classement) < 3:
            self.afficher_sortie_quiz(
                "Il faut au moins trois équipes pour jouer la manche finale."
            )
            return

        if len(classement) == 3:
            self.demarrer_manche_finale(classement)

            return

        score_troisieme = classement[2].scoreTotal

        # Vérification uniquement s'il existe une 4e équipe
        if len(classement) > 3 and classement[3].scoreTotal == score_troisieme:

            a_departager = []

            for equipe in classement:
                if equipe.scoreTotal == score_troisieme:
                    a_departager.append(equipe)

            self.equipes_finalistes = []

            self.departager_equipes(a_departager)


        else:

            qualifiees = classement[:3]

            self.demarrer_manche_finale(qualifiees)

            # Plus tard :
            # self.demarrer_manche_finale(qualifiees)

    def departager_equipes(self, equipes):

        self.equipes_departage = equipes

        if not hasattr(self, "equipes_finalistes"):
            self.equipes_finalistes = []

        self.vider_fenetre()
        self.fenetre.title("Manche de départage")

        self.afficher_sortie_quiz(
            "Équipes au départage :\n"
            + "\n".join(e.nom for e in equipes)
        )

        if not self.mes_questions:
            return

        tk.Label(
            self.fenetre,
            text="Choisissez la question de départage",
            font=self.sous_titre_font,
        ).pack(pady=30)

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
            command=lambda: self.afficher_question_departage(
                choix.current(),
                equipes
            ),
        ).pack(pady=15)

    def afficher_question_departage(self, index, equipes):
        self.vider_fenetre()
        self.fenetre.title("Question départage")

        question = self.mes_questions[index]

        self.afficher_sortie_quiz(
            "Question :\n\n" + question.question
        )

        tk.Label(
            self.fenetre,
            text="Équipes au départage :\n\n"
                 + "\n".join(e.nom for e in equipes),
            font=self.texte_font,
        ).pack(pady=20)

        tk.Button(
            self.fenetre,
            text="Afficher la réponse",
            command=lambda: self.afficher_reponse_departage(
                question,
                equipes
            ),
        ).pack(pady=15)

    def afficher_reponse_departage(self, question, equipes):
        self.vider_fenetre()
        self.fenetre.title("Réponse départage")

        self.afficher_sortie_quiz(
            "Réponse :\n\n" + question.reponse
        )

        tk.Label(
            self.fenetre,
            text="Quelle équipe a répondu ?",
            font=self.texte_font,
        ).pack(pady=20)

        for equipe in equipes:
            tk.Button(
                self.fenetre,
                text=equipe.nom,
                width=20,
                command=lambda e=equipe: self.gagner_departage(e)
            ).pack(pady=5)

    def gagner_departage(self, equipe):

        # l'équipe gagne sa place en finale
        self.equipes_finalistes.append(equipe)

        # elle sort du départage
        if equipe in self.equipes_departage:
            self.equipes_departage.remove(equipe)

        try:
            self.save_teams(self.equipes)
        except OSError:
            pass

        # Si on a 3 finalistes
        if len(self.equipes_finalistes) == 3:
            self.afficher_sortie_quiz(
                "Les équipes qualifiées pour la finale sont :\n\n"
                +
                "\n".join(
                    e.nom for e in self.equipes_finalistes
                )
            )

            self.demarrer_manche_finale(
                self.equipes_finalistes
            )

            return

        # Sinon on continue uniquement s'il reste des équipes
        if len(self.equipes_finalistes) < 3:
            self.afficher_sortie_quiz(
                equipe.nom + " gagne sa place en finale !\n\n"
                             "Places restantes : "
                +
                str(3 - len(self.equipes_finalistes))
            )

            self.departager_equipes(
                self.equipes_departage
            )

    def demarrer_manche_finale(self, finalistes):

        self.finalistes = finalistes

        self.vider_fenetre()
        self.fenetre.title("Manche finale")

        tk.Label(
            self.fenetre,
            text="Manche finale",
            font=self.titre_font
        ).pack(pady=20)

        tk.Label(
            self.fenetre,
            text="Choisissez la question",
            font=self.sous_titre_font
        ).pack(pady=15)

        choix = ttk.Combobox(
            self.fenetre,
            values=[q.question for q in self.mes_questions],
            state="readonly",
            width=80
        )

        choix.current(0)
        choix.pack(pady=15)

        tk.Button(
            self.fenetre,
            text="Afficher la question",
            font=self.bouton_font,
            command=lambda:
            self.afficher_question_finale(
                choix.current()
            )
        ).pack(pady=10)

        tk.Button(
            self.fenetre,
            text="Afficher la réponse",
            font=self.bouton_font,
            command=self.afficher_reponse_finale
        ).pack(pady=10)

        tk.Button(
            self.fenetre,
            text="Réactiver les réponses",
            font=self.bouton_font,
            command=self.reactiver_reponses_finale
        ).pack(pady=10)

        tk.Button(
            self.fenetre,
            text="Retour au menu principal",
            font=self.bouton_font,
            width=self.bouton_width,
            command=self.afficher_menu_principal,
        ).pack(pady=10)

        self.afficher_sortie_quiz(
            "Finale prête !\n\n"
            +
            self.finalistes[0].nom
            +
            " : Ctrl gauche\n\n"
            +
            self.finalistes[1].nom
            +
            " : Espace\n\n"
            +
            self.finalistes[2].nom
            +
            " : Ctrl droit"
        )

    def afficher_question_finale(self, index):

        if index < 0:
            return

        self.question_finale = self.mes_questions[index]

        self.afficher_sortie_quiz(
            "Question finale :\n\n"
            +
            self.question_finale.question
        )

        self.activer_reponses_finales()

    def reponse_finale(self, equipe):

        if not self.touche_reponse_active:
            return

        self.touche_reponse_active = False

        self.quiz_output_window.unbind("<Control_L>")
        self.quiz_output_window.unbind("<space>")
        self.quiz_output_window.unbind("<Control_R>")

        self.afficher_sortie_quiz(
            "\n\nL'ÉQUIPE "
            +
            equipe.nom
            +
            "\n\nA RÉPONDU !"
        )

    def activer_reponses_finales(self):

        self.touche_reponse_active = True

        self.quiz_output_window.bind(
            "<Control_L>",
            lambda event:
            self.reponse_finale(
                self.finalistes[0]
            )
        )

        self.quiz_output_window.bind(
            "<space>",
            lambda event:
            self.reponse_finale(
                self.finalistes[1]
            )
        )

        self.quiz_output_window.bind(
            "<Control_R>",
            lambda event:
            self.reponse_finale(
                self.finalistes[2]
            )
        )

        self.quiz_jokers_label.config(
            text=
            self.finalistes[0].nom + " (Ctrl gauche)   |   "
            + self.finalistes[1].nom + " (Espace)   |   "
            + self.finalistes[2].nom + " (Ctrl droit)"
        )

    def afficher_reponse_finale(self):
        self.afficher_sortie_quiz(
            "Réponse :\n\n"
            +
            self.question_finale.reponse
        )

    def reactiver_reponses_finale(self):

        self.touche_reponse_active = True

        self.activer_reponses_finales()

        self.quiz_output_window.focus_force()