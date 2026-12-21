# Module notes : saisie des notes, moyenne et bulletin

MATIERES = ("Python", "Mathématiques", "Anglais")

# Fonction lambda : moyenne de trois notes
moyenne_trois_notes = lambda n1, n2, n3: (n1 + n2 + n3) / 3


def calculer_moyenne(notes):
    """Retourne la moyenne des notes d'un dictionnaire."""
    return sum(notes.values()) / len(notes)


def saisir_notes(etudiant):
    """Demande les trois notes (entre 0 et 20) et les range dans l'étudiant."""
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
    """Affiche le bulletin de notes d'un étudiant."""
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