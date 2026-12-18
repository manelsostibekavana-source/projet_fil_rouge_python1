# Partie 9 : fonctions + fonction lambda

FILIERES = ("GELO", "SRT", "DevWeb")
MATIERES = ("Python", "Mathématiques", "Anglais")

# Lambda : moyenne de trois notes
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
    for e in etudiants:
        if e["matricule"] == matricule:
            return e
    return None


def ajouter_etudiant(etudiants):
    matricule = input("Matricule : ").strip().upper()
    nom = input("Nom : ").strip().upper()
    prenom = input("Prénom : ").strip().capitalize()
    age = input("Âge : ").strip()
    print("Filières :", ", ".join(FILIERES))
    filiere = input("Filière : ").strip()

    if not age.isdigit() or int(age) < 16:
        print("Erreur : l'âge doit être un nombre supérieur ou égal à 16.")
    elif rechercher_etudiant(etudiants, matricule) is not None:
        print("Erreur : ce matricule existe déjà.")
    elif filiere not in FILIERES:
        print("Erreur : filière inconnue.")
    else:
        etudiants.append({"matricule": matricule, "nom": nom, "prenom": prenom,
                          "age": int(age), "filiere": filiere})
        print("Étudiant enregistré avec succès !")


def afficher_etudiants(etudiants):
    tri = input("Trier par (nom/age/matricule) ou Entrée : ").strip().lower()
    if tri in ("nom", "age", "matricule"):
        etudiants.sort(key=lambda e: e[tri])
    for i in range(len(etudiants)):
        e = etudiants[i]
        print(i, "-", e["matricule"], e["nom"], e["prenom"], e["age"], "ans", e["filiere"])
    print("Nombre total d'étudiants :", len(etudiants))


def calculer_moyenne(notes):
    return sum(notes.values()) / len(notes)


def saisir_notes(etudiant):
    notes = {}
    for matiere in MATIERES:
        valide = False
        while not valide:
            saisie = input("Note en " + matiere + " (0-20) : ").strip().replace(",", ".")
            if not saisie.replace(".", "", 1).isdigit():
                print("Erreur : saisir un nombre positif.")
            elif float(saisie) > 20:
                print("Erreur : la note doit être comprise entre 0 et 20.")
            else:
                notes[matiere] = float(saisie)
                valide = True
    etudiant["notes"] = notes
    print("Notes enregistrées. Moyenne :", f"{calculer_moyenne(notes):.2f}")


def generer_bulletin(etudiant):
    if "notes" not in etudiant:
        print("Cet étudiant n'a pas encore de notes.")
        return
    moyenne = calculer_moyenne(etudiant["notes"])
    print("\n" + "=" * 34)
    print("        BULLETIN DE NOTES")
    print("=" * 34)
    print("Matricule :", etudiant["matricule"])
    print("Nom       :", etudiant["nom"])
    print("Prénom    :", etudiant["prenom"])
    print("\nMatières            Notes")
    print("-" * 34)
    for matiere, note in etudiant["notes"].items():
        print(f"{matiere:<20}{note:g}")
    print("-" * 34)
    print(f"{'Moyenne générale':<20}{moyenne:.2f}")
    if moyenne >= 10:
        print("Décision : ADMIS")
    else:
        print("Décision : AJOURNÉ")
    print("=" * 34)


def statistiques_classe(etudiants):
    moyennes = []
    for e in etudiants:
        if "notes" in e:
            moyennes.append(calculer_moyenne(e["notes"]))

    print("\n" + "=" * 34)
    print("     STATISTIQUES DE LA CLASSE")
    print("=" * 34)
    print("Nombre d'étudiants :", len(etudiants))
    print("Étudiants évalués  :", len(moyennes))

    if len(moyennes) > 0:
        admis = 0
        for m in moyennes:
            if m >= 10:
                admis += 1
        print("Étudiants admis    :", admis)
        print("Étudiants ajournés :", len(moyennes) - admis)
        print(f"Moyenne de la classe : {sum(moyennes) / len(moyennes):.2f}")
        print(f"Meilleure moyenne    : {max(moyennes):.2f}")
        print(f"Plus faible moyenne  : {min(moyennes):.2f}")
        print("Étudiants ayant une moyenne >= 15 :")
        for e in etudiants:
            if "notes" in e and calculer_moyenne(e["notes"]) >= 15:
                print(f"- {e['prenom']} {e['nom']} : {calculer_moyenne(e['notes']):.2f}")
    print("=" * 34)


def demander_etudiant(etudiants):
    e = rechercher_etudiant(etudiants, input("Matricule : ").strip().upper())
    if e is None:
        print("Aucun étudiant avec ce matricule.")
    return e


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
