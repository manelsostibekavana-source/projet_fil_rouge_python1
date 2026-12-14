# Partie 4 : tuples (filières)

# Tuple des filières existantes (non modifiable)
FILIERES = ("GELO", "SRT", "DevWeb")

# Afficher les filières et leur nombre
print("Filières :", ", ".join(FILIERES))
print("Nombre de filières :", len(FILIERES))

matricule_existant = "ETU001"

choix = ""
while choix != "7":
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
    choix = input("Votre choix : ").strip()

    if choix == "1":
        print("\n--- Nouvel étudiant ---")
        matricule = input("Matricule : ").strip().upper()
        nom = input("Nom : ").strip().upper()
        prenom = input("Prénom : ").strip().capitalize()
        age_saisi = input("Âge : ").strip()
        print("Filières disponibles :", ", ".join(FILIERES))
        filiere_saisie = input("Filière : ").strip()

        # Vérifier que la filière appartient au tuple
        filiere = None
        for f in FILIERES:
            if f.lower() == filiere_saisie.lower():
                filiere = f

        if not age_saisi.isdigit():
            print("Erreur : l'âge doit être un nombre entier.")
        elif int(age_saisi) < 16:
            print("Erreur : l'âge doit être supérieur ou égal à 16 ans.")
        elif matricule == matricule_existant:
            print("Erreur : le matricule", matricule, "existe déjà.")
        elif filiere is None:
            print("Erreur : filière inconnue. Choisir parmi :", ", ".join(FILIERES))
        else:
            etudiant = {
                "matricule": matricule,
                "nom": nom,
                "prenom": prenom,
                "age": int(age_saisi),
                "filiere": filiere,
            }
            print("Étudiant enregistré avec succès !")
            print("\n--- Résumé ---")
            print("Matricule :", etudiant["matricule"])
            print("Nom       :", etudiant["nom"])
            print("Prénom    :", etudiant["prenom"])
            print("Âge       :", etudiant["age"], "ans")
            print("Filière   :", etudiant["filiere"])
    elif choix in ("2", "3", "4", "5", "6"):
        print("Fonctionnalité à venir.")
    elif choix == "7":
        print("Au revoir !")
    else:
        print("Choix invalide, entrez un nombre de 1 à 7.")
