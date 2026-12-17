# Partie 8 : statistiques de la classe

FILIERES = ("GELO", "SRT", "DevWeb")
print("Filières :", ", ".join(FILIERES))
print("Nombre de filières :", len(FILIERES))

MATIERES = ("Python", "Mathématiques", "Anglais")
etudiants = []   # liste de dictionnaires : chaque ajout y est enregistré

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
        # Ajouter un ou plusieurs étudiants dans la liste
        continuer = "o"
        while continuer == "o":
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

            # Le matricule existe-t-il déjà dans la liste ?
            existe = False
            for e in etudiants:
                if e["matricule"] == matricule:
                    existe = True

            if not age_saisi.isdigit():
                print("Erreur : l'âge doit être un nombre entier.")
            elif int(age_saisi) < 16:
                print("Erreur : l'âge doit être supérieur ou égal à 16 ans.")
            elif existe:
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
                etudiants.append(etudiant)   # ajout dans la liste
                print("Étudiant enregistré avec succès !")
                print("\n--- Résumé ---")
                print("Matricule :", etudiant["matricule"])
                print("Nom       :", etudiant["nom"])
                print("Prénom    :", etudiant["prenom"])
                print("Âge       :", etudiant["age"], "ans")
                print("Filière   :", etudiant["filiere"])
            continuer = input("Ajouter un autre étudiant ? (o/n) : ").strip().lower()

    elif choix == "2":
        # Afficher la liste complète et le nombre total
        if len(etudiants) == 0:
            print("Aucun étudiant enregistré.")
        else:
            for i in range(len(etudiants)):
                e = etudiants[i]
                print(i, "-", e["matricule"], e["nom"], e["prenom"], e["age"], "ans", e["filiere"])
            print("Nombre total d'étudiants :", len(etudiants))

            # Trier selon un critère choisi
            tri = input("Trier par (nom/age/matricule) ou Entrée pour ignorer : ").strip().lower()
            if tri in ("nom", "age", "matricule"):
                etudiants.sort(key=lambda e: e[tri])
                print("Liste triée par", tri, ":")
                for e in etudiants:
                    print("-", e["matricule"], e["nom"], e["prenom"], e["age"], "ans", e["filiere"])

            # Afficher un étudiant à partir de son indice
            indice = input("Voir un étudiant par indice (Entrée pour ignorer) : ").strip()
            if indice.isdigit() and int(indice) < len(etudiants):
                print(etudiants[int(indice)])
            elif indice != "":
                print("Indice invalide.")

    elif choix == "3":
        # Rechercher un étudiant par matricule
        matricule = input("Matricule recherché : ").strip().upper()
        trouve = None
        for e in etudiants:
            if e["matricule"] == matricule:
                trouve = e
        if trouve is None:
            print("Aucun étudiant avec ce matricule.")
        else:
            print("Étudiant trouvé :", trouve)
            print("Appartient à la liste :", trouve in etudiants)

    elif choix == "4":
        # Partie 6 : enregistrer les trois notes d'un étudiant
        matricule = input("Matricule : ").strip().upper()
        trouve = None
        for e in etudiants:
            if e["matricule"] == matricule:
                trouve = e
        if trouve is None:
            print("Aucun étudiant avec ce matricule.")
        else:
            notes = {}   # dictionnaire des notes
            for matiere in MATIERES:
                valide = False
                while not valide:
                    saisie = input("Note en " + matiere + " (0-20) : ").strip().replace(",", ".")
                    try:
                        note = float(saisie)          # conversion en nombre
                    except ValueError:
                        print("Erreur : saisir un nombre.")
                        continue
                    if 0 <= note <= 20:               # note comprise entre 0 et 20
                        notes[matiere] = note
                        valide = True
                    else:
                        print("Erreur : la note doit être comprise entre 0 et 20.")
            trouve["notes"] = notes
            # Calcul de la moyenne
            moyenne = sum(notes.values()) / len(notes)
            print("Notes enregistrées. Moyenne :", f"{moyenne:.2f}")

    elif choix == "5":
        # Partie 7 : générer le bulletin de notes
        matricule = input("Matricule : ").strip().upper()
        trouve = None
        for e in etudiants:
            if e["matricule"] == matricule:
                trouve = e
        if trouve is None:
            print("Aucun étudiant avec ce matricule.")
        else:
            notes = trouve.get("notes", {})
            if len(notes) == 0:
                print("Cet étudiant n'a pas encore de notes.")
            else:
                moyenne = sum(notes.values()) / len(notes)
                print("\n" + "=" * 34)
                print("        BULLETIN DE NOTES")
                print("=" * 34)
                print("Matricule :", trouve["matricule"])
                print("Nom       :", trouve["nom"])
                print("Prénom    :", trouve["prenom"])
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

    elif choix == "6":
        # Partie 8 : statistiques de la classe
        evalues = []     # étudiants qui ont des notes
        moyennes = []    # leurs moyennes (même ordre)
        for e in etudiants:
            if len(e.get("notes", {})) > 0:
                evalues.append(e)
                moyennes.append(sum(e["notes"].values()) / len(e["notes"]))

        print("\n" + "=" * 34)
        print("     STATISTIQUES DE LA CLASSE")
        print("=" * 34)
        print("Nombre d'étudiants :", len(etudiants))
        print("Étudiants évalués  :", len(evalues))

        if len(evalues) > 0:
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
    elif choix == "7":
        print("Au revoir !")
    else:
        print("Choix invalide, entrez un nombre de 1 à 7.")
