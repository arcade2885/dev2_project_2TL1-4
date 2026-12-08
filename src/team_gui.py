import tkinter as tk
from tkinter import ttk

if __package__:
    from .equipe import CreerEquipe, SameNameError, supp_equipe, vider_equipes
    from .storage import save_data_equipe
else:
    from equipe import CreerEquipe, SameNameError, supp_equipe, vider_equipes
    from storage import save_data_equipe


class TeamManagementGUI:
    def __init__(
        self,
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
    ):
        self.fenetre = fenetre
        self.equipes = equipes
        self.vider_fenetre = vider_fenetre
        self.afficher_menu_principal = afficher_menu_principal
        self.taille_fenetre = taille_fenetre
        self.titre_font = titre_font
        self.texte_font = texte_font
        self.bouton_font = bouton_font
        self.bouton_width = bouton_width
        self.save_teams = save_teams

    def afficher_gestion_equipes(self):
        self.vider_fenetre()
        self.fenetre.title("Gestion des équipes")
        self.fenetre.geometry(self.taille_fenetre)

        tk.Label(
            self.fenetre,
            text="Gestion des équipes",
            font=self.titre_font,
        ).pack(pady=20)

        options = (
            ("Créer une équipe", self.creer_equipe),
            ("Renommer une équipe", self.afficher_renommer_equipe),
            ("Réinitialiser les scores", self.afficher_reset_scores),
            ("Supprimer une équipe", self.afficher_supprimer_equipes),
            ("Supprimer toutes les équipes", self.afficher_supp_tt_equipe),
        )
        for texte, action in options:
            tk.Button(
                self.fenetre,
                text=texte,
                font=self.bouton_font,
                width=self.bouton_width,
                command=action,
            ).pack(pady=8)

        tk.Button(
            self.fenetre,
            text="Retour au menu principal",
            font=self.bouton_font,
            width=self.bouton_width,
            command=self.afficher_menu_principal,
        ).pack(pady=25)

    def creer_equipe(self):
        self.vider_fenetre()
        self.fenetre.title("Créer une équipe")
        self.fenetre.geometry(self.taille_fenetre)
        tk.Label(
            self.fenetre,
            text="Créer une équipe",
            font=self.titre_font,
            bg="#f0f0f0",
        ).pack()
        tk.Label(self.fenetre, text="Créer une équipe").pack()
        tk.Label(self.fenetre, text="Nom de l'équipe :").pack()
        boite_equipe = tk.Entry(self.fenetre)
        boite_equipe.pack(pady=10)

        def ajouter_equipe():
            input_nom = boite_equipe.get()
            if not input_nom:
                tk.Label(
                    self.fenetre,
                    text="Veuillez entrer un nom d'équipe.",
                ).pack(pady=10)
                return
            try:
                new_team = CreerEquipe(input_nom, self.equipes)
                self.equipes.append(new_team)
            except SameNameError as erreur:
                tk.Label(self.fenetre, text=str(erreur)).pack()
                return
            try:
                self.save_teams(self.equipes)
            except OSError as erreur:
                tk.Label(
                    self.fenetre,
                    text=f"Équipe ajoutée en mémoire, mais sauvegarde impossible : {erreur}",
                ).pack()
            else:
                tk.Label(self.fenetre, text="Équipe ajoutée avec succès !").pack()

        tk.Button(
            self.fenetre,
            text="Ajouter",
            command=ajouter_equipe,
        ).pack(pady=10)
        tk.Button(
            self.fenetre,
            text="Retour à la gestion des équipes",
            command=self.afficher_gestion_equipes,
        ).pack(pady=10)
        tk.Button(
            self.fenetre,
            text="Retour à l'accueil",
            command=self.afficher_menu_principal,
        ).pack()

    def afficher_reset_scores(self):
        self.vider_fenetre()
        self.fenetre.title("Réinitialiser les scores")

        tk.Label(
            self.fenetre,
            text="Réinitialiser les scores",
            font=self.titre_font,
        ).pack(pady=20)
        tk.Label(
            self.fenetre,
            text="Êtes-vous sûr de vouloir remettre\nles scores de toutes les équipes à 0 ?",
            font=self.texte_font,
        ).pack(pady=20)

        def confirmer():
            for equipe in self.equipes:
                equipe.scoreTotal = 0
                equipe.jokerUtilise = False

            self.save_teams(self.equipes)
            self.vider_fenetre()
            self.fenetre.title("Scores réinitialisés")
            tk.Label(
                self.fenetre,
                text="Scores réinitialisés !",
                font=self.titre_font,
            ).pack(pady=50)
            tk.Button(
                self.fenetre,
                text="Continuer",
                font=self.bouton_font,
                width=20,
                command=self.afficher_menu_principal,
            ).pack(pady=20)

        tk.Button(
            self.fenetre,
            text="Oui",
            font=self.bouton_font,
            width=20,
            command=confirmer,
        ).pack(pady=10)
        tk.Button(
            self.fenetre,
            text="Non",
            font=self.bouton_font,
            width=20,
            command=self.afficher_gestion_equipes,
        ).pack(pady=10)

    def afficher_renommer_equipe(self):
        self.vider_fenetre()
        self.fenetre.title("Renommer une équipe")

        tk.Label(
            self.fenetre,
            text="Renommer une équipe",
            font=self.titre_font,
        ).pack(pady=20)

        if not self.equipes:
            tk.Label(
                self.fenetre,
                text="Aucune équipe n'existe.",
                font=self.texte_font,
            ).pack(pady=20)
            tk.Button(
                self.fenetre,
                text="Retour au menu principal",
                font=self.bouton_font,
                width=self.bouton_width,
                command=self.afficher_menu_principal,
            ).pack(pady=20)
            return

        choix_equipe = ttk.Combobox(
            self.fenetre,
            values=[f"{equipe.id} - {equipe.nom}" for equipe in self.equipes],
            state="readonly",
            width=50,
        )
        choix_equipe.current(0)
        choix_equipe.pack(pady=10)
        tk.Label(self.fenetre, text="Nouveau nom :").pack()
        entree_nouveau_nom = tk.Entry(self.fenetre)
        entree_nouveau_nom.pack()
        message = tk.Label(self.fenetre, text="")
        message.pack(pady=10)

        def renommer():
            nouveau_nom = entree_nouveau_nom.get()
            if not nouveau_nom:
                message.config(text="Veuillez entrer un nouveau nom.")
                return

            equipe = self.equipes[choix_equipe.current()]
            if nouveau_nom in [e.nom for e in self.equipes]:
                message.config(
                    text="Le nom de l'équipe ne peut pas être le même qu'une équipe existante."
                )
                return

            equipe.nom = nouveau_nom
            self.save_teams(self.equipes)
            choix_equipe["values"] = [
                f"{e.id} - {e.nom}" for e in self.equipes
            ]
            choix_equipe.current(self.equipes.index(equipe))
            message.config(text=f"Équipe renommée en {nouveau_nom}.")

        tk.Button(
            self.fenetre,
            text="Renommer",
            font=self.bouton_font,
            width=self.bouton_width,
            command=renommer,
        ).pack(pady=10)
        tk.Button(
            self.fenetre,
            text="Retour à la gestion des équipes",
            command=self.afficher_gestion_equipes,
        ).pack()
        tk.Button(
            self.fenetre,
            text="Retour au menu principal",
            font=self.bouton_font,
            width=self.bouton_width,
            command=self.afficher_menu_principal,
        ).pack(pady=10)

    def afficher_supprimer_equipes(self):
        self.vider_fenetre()
        self.fenetre.title("Supprimer une équipe")
        tk.Label(self.fenetre, text="Supprimer une équipe").pack()

        if not self.equipes:
            tk.Label(self.fenetre, text="Aucune équipe existe").pack()
            tk.Button(
                self.fenetre,
                text="Annuler",
                command=self.afficher_gestion_equipes,
            ).pack()
            return

        noms_equipes = [
            str(equipe.id) + equipe.nom for equipe in self.equipes
        ]
        choix_equipe = ttk.Combobox(
            self.fenetre,
            values=noms_equipes,
            state="readonly",
        )
        choix_equipe.current(0)
        choix_equipe.pack()

        def supprimer():
            equipe = self.equipes[choix_equipe.current()]
            self.vider_fenetre()
            tk.Label(
                self.fenetre,
                text="Supprimer l'équipe " + equipe.nom,
            ).pack(pady=10)

            def confirmation():
                supp_equipe(self.equipes, equipe.id)
                self.save_teams(self.equipes)
                self.vider_fenetre()
                tk.Label(self.fenetre, text="Equipe supprimer").pack()
                tk.Button(
                    self.fenetre,
                    text="continuer",
                    command=self.afficher_gestion_equipes,
                ).pack(pady=10)

            tk.Button(
                self.fenetre,
                text="oui",
                command=confirmation,
            ).pack(
                pady=10)
            tk.Button(
                self.fenetre,
                text="non",
                command=self.afficher_gestion_equipes,
            ).pack(
                pady=10)

        tk.Button(
            self.fenetre,
            text="Annuler",
            command=self.afficher_gestion_equipes,
        ).pack(
            pady=10)
        tk.Button(
            self.fenetre,
            text="Supprimer",
            command=supprimer,
        ).pack(
            pady=10)

    def afficher_supp_tt_equipe(self):
        self.vider_fenetre()
        self.fenetre.title("Supprimer tout les équipes")
        tk.Label(
            self.fenetre,
            text="Supprimer toutes les équipes",
        ).pack(pady=10)
        tk.Label(
            self.fenetre,
            text="Etes-vous vraiment sur de vouloir SUPPRIMER TOUTES LES EQUIPES ?",
        ).pack(pady=10)

        def confirmation():
            self.vider_fenetre()
            tk.Label(
                self.fenetre,
                text="Aucun retour en arriere possible",
            ).pack(
                pady=10)

            def double_confirm():
                vider_equipes(self.equipes)
                self.save_teams(self.equipes)
                self.vider_fenetre()
                tk.Label(
                    self.fenetre,
                    text="Toutes les équipe ont été supprimées",
                ).pack(
                    pady=10)
                tk.Button(
                    self.fenetre,
                    text="Continuer",
                    command=self.afficher_gestion_equipes,
                ).pack(
                    pady=10)

            tk.Button(
                self.fenetre,
                text="oui",
                command=double_confirm,
            ).pack(
                pady=10)
            tk.Button(
                self.fenetre,
                text="non",
                command=self.afficher_gestion_equipes,
            ).pack(
                pady=10)

        tk.Button(
            self.fenetre,
            text="Annuler",
            command=self.afficher_gestion_equipes,
        ).pack(
            pady=10)
        tk.Button(
            self.fenetre,
            text="Supprimer",
            command=confirmation,
        ).pack(
            pady=10)

    def afficher_equipes(self):
        self.vider_fenetre()
        self.fenetre.title("Équipes")

        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Treeview",
            background="#f5f5f5",
            foreground="black",
            fieldbackground="#f5f5f5",
            rowheight=32,
            font=self.texte_font,
        )
        style.configure(
            "Treeview.Heading",
            background="#4f81bd",
            foreground="white",
            font=("Arial", 14, "bold"),
        )
        style.map(
            "Treeview",
            background=[("selected", "#87ceeb")],
            foreground=[("selected", "black")],
        )

        tk.Label(
            self.fenetre,
            text="Équipes existantes",
            font=self.titre_font,
        ).pack(pady=20)

        if not self.equipes:
            tk.Label(
                self.fenetre,
                text="Aucune équipe n'existe.",
                font=self.texte_font,
            ).pack(pady=20)
        else:
            tableau = ttk.Treeview(
                self.fenetre,
                columns=("id", "nom", "score", "jokerUtilise"),
                show="headings",
                height=10,
            )
            tableau.heading("id", text="ID")
            tableau.heading("nom", text="Nom")
            tableau.heading("score", text="Score")
            tableau.heading("jokerUtilise", text="Joker Utilisé")
            tableau.column("id", width=80, anchor="center")
            tableau.column("nom", width=300, anchor="center")
            tableau.column("score", width=120, anchor="center")
            tableau.column("jokerUtilise", width=150, anchor="center")
            for equipe in self.equipes:
                joker_status = "Oui" if equipe.jokerUtilise else "Non"
                tableau.insert(
                    "",
                    "end",
                    values=(
                        equipe.id,
                        equipe.nom,
                        equipe.scoreTotal,
                        joker_status,
                    ),
                )
            tableau.pack(pady=10)

        tk.Button(
            self.fenetre,
            text="Retour au menu principal",
            font=self.bouton_font,
            width=self.bouton_width,
            command=self.afficher_menu_principal,
        ).pack(pady=20)
