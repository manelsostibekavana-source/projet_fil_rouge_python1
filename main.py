# Partie 9 : fonctions + fonction lambda

FILIERES = ("GELO", "SRT", "DevWeb")
MATIERES = ("Python", "Mathématiques", "Anglais")

# Fonction lambda : moyenne de trois notes
moyenne_trois_notes = lambda n1, n2, n3: (n1 + n2 + n3) / 3


def afficher_menu():
    print("\n" + "=" * 40)
    print("      GESTION DES ETUDIANTS")
    print("=" * 40)
    print("1. Ajouter un étudiant")
    print("2. Afficher les étudiants")
    print("3. Rechercher un étudiant")
    print("4. Enregistrer les notes")
    print("5. Afficher le bulletin d'un étudiant")
    print("6. Afficher les statistiques")
    print("7. Quitter")
    print("=" * 40)


def rechercher_etudiant(etudiants, matricule):
    """Retourne l'étudiant ayant ce matricule, ou None."""
    for e in etudiants:
        if e["matricule"] == matricule:
            return e
    return None


def ajouter_etudiant(etudiants):
    print("\n--- Nouvel étudiant ---")
    matricule = input("Matricule : ").strip().upper()
    nom = input("Nom : ").strip().upper()
    prenom = input("Prénom : ").strip().capitalize()
    age_saisi = input("Âge : ").strip()
    print("Filières disponibles :", ", ".join(FILIERES))
    filiere_saisie = input("Filière : ").strip()

    filiere = None
    for f in FILIERES:
        if f.lower() == filiere_saisie.lower():
            filiere = f

    if not age_saisi.isdigit():
        print("Erreur : l'âge doit être un nombre entier.")
    elif int(age_saisi) < 16:
        print("Erreur : l'âge doit être supérieur ou égal à 16 ans.")
    elif rechercher_etudiant(etudiants, matricule) is not None:
        print("Erreur : le matricule", matricule, "existe déjà.")
    elif filiere is None:
        print("Erreur : filière inconnue.")
    else:
        etudiants.append({
            "matricule": matricule,
            "nom": nom,
            "prenom": prenom,
            "age": int(age_saisi),
            "filiere": filiere,
        })
        print("Étudiant enregistré avec succès !")


def afficher_etudiants(etudiants):
    if len(etudiants) == 0:
        print("Aucun étudiant enregistré.")
        return
    for i in range(len(etudiants)):
        e = etudiants[i]
        print(i, "-", e["matricule"], e["nom"], e["prenom"], e["age"], "ans", e["filiere"])
    print("Nombre total d'étudiants :", len(etudiants))

    tri = input("Trier par (nom/age/matricule) ou Entrée pour ignorer : ").strip().lower()
    if tri in ("nom", "age", "matricule"):
        etudiants.sort(key=lambda e: e[tri])
        print("Liste triée par", tri)
        for e in etudiants:
            print("-", e["matricule"], e["nom"], e["prenom"], e["age"], "ans", e["filiere"])


def saisir_notes(etudiant):
    notes = {}
    for matiere in MATIERES:
        valide = False
        while not valide:
            saisie = input("Note en " + matiere + " (0-20) : ").strip().replace(",", ".")
            try:
                note = float(saisie)
            except ValueError:
                print("Erreur : saisir un nombre.")
                continue
            if 0 <= note <= 20:
                notes[matiere] = note
                valide = True
            else:
                print("Erreur : la note doit être comprise entre 0 et 20.")
    etudiant["notes"] = notes
    print("Notes enregistrées. Moyenne :", f"{calculer_moyenne(notes):.2f}")


def calculer_moyenne(notes):
    return sum(notes.values()) / len(notes)


def generer_bulletin(etudiant):
    notes = etudiant.get("notes", {})
    if len(notes) == 0:
        print("Cet étudiant n'a pas encore de notes.")
        return
    moyenne = calculer_moyenne(notes)
    print("\n" + "=" * 34)
    print("        BULLETIN DE NOTES")
    print("=" * 34)
    print("Matricule :", etudiant["matricule"])
    print("Nom       :", etudiant["nom"])
    print("Prénom    :", etudiant["prenom"])
    print("\nMatières            Notes")
    print("-" * 34)
    for matiere, note in notes.items():
        print(f"{matiere:<20}{note:g}")
    print("-" * 34)
    print(f"{'Moyenne générale':<20}{moyenne:.2f}")
    if moyenne >= 10:
        print("Décision : ADMIS")
    else:
        print("Décision : AJOURNÉ")
    print("=" * 34)


def statistiques_classe(etudiants):
    evalues = []
    for e in etudiants:
        if len(e.get("notes", {})) > 0:
            evalues.append(e)

    print("\n" + "=" * 34)
    print("     STATISTIQUES DE LA CLASSE")
    print("=" * 34)
    print("Nombre d'étudiants :", len(etudiants))
    print("Étudiants évalués  :", len(evalues))

    if len(evalues) > 0:
        moyennes = []
        for e in evalues:
            moyennes.append(calculer_moyenne(e["notes"]))
        admis = 0
        for m in moyennes:
            if m >= 10:
                admis += 1
        print("Étudiants admis    :", admis)
        print("Étudiants ajournés :", len(evalues) - admis)
        print(f"Moyenne de la classe : {sum(moyennes) / len(moyennes):.2f}")
        print(f"Meilleure moyenne    : {max(moyennes):.2f}")
        print(f"Plus faible moyenne  : {min(moyennes):.2f}")
        print("Étudiants ayant une moyenne >= 15 :")
        for i in range(len(evalues)):
            if moyennes[i] >= 15:
                print(f"- {evalues[i]['prenom']} {evalues[i]['nom']} : {moyennes[i]:.2f}")
    print("=" * 34)


def demander_etudiant(etudiants):
    """Demande un matricule et retourne l'étudiant (ou None)."""
    etudiant = rechercher_etudiant(etudiants, input("Matricule : ").strip().upper())
    if etudiant is None:
        print("Aucun étudiant avec ce matricule.")
    return etudiant


# ----- Programme principal -----
etudiants = []
print("Test lambda (15, 12, 16) :", round(moyenne_trois_notes(15, 12, 16), 2))

choix = ""
while choix != "7":
    afficher_menu()
    choix = input("Votre choix : ").strip()

    if choix == "1":
        continuer = "o"
        while continuer == "o":
            ajouter_etudiant(etudiants)
            continuer = input("Ajouter un autre étudiant ? (o/n) : ").strip().lower()
    elif choix == "2":
        afficher_etudiants(etudiants)
    elif choix == "3":
        e = demander_etudiant(etudiants)
        if e is not None:
            print("Étudiant trouvé :", e)
    elif choix == "4":
        e = demander_etudiant(etudiants)
        if e is not None:
            saisir_notes(e)
    elif choix == "5":
        e = demander_etudiant(etudiants)
        if e is not None:
            generer_bulletin(e)
    elif choix == "6":
        statistiques_classe(etudiants)
    elif choix == "7":
        print("Au revoir !")
    else:
        print("Choix invalide, entrez un nombre de 1 à 7.")
