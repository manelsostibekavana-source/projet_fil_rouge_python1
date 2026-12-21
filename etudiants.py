# Module etudiants : gestion des étudiants 

FILIERES = ("GELO", "SRT", "DevWeb")


def rechercher_etudiant(etudiants, matricule):
    """Retourne l'étudiant qui a ce matricule, ou None s'il n'existe pas."""
    for e in etudiants:
        if e["matricule"] == matricule:
            return e
    return None


def demander_etudiant(etudiants):
    """Demande un matricule et retourne l'étudiant correspondant (ou None)."""
    e = rechercher_etudiant(etudiants, input("Matricule : ").strip().upper())
    if e is None:
        print("Aucun étudiant avec ce matricule.")
    return e


def ajouter_etudiant(etudiants):
    """Saisit un étudiant, vérifie les informations et l'ajoute à la liste."""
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
    """Affiche la liste des étudiants (avec tri facultatif) et leur nombre."""
    tri = input("Trier par (nom/age/matricule) ou Entrée : ").strip().lower()
    if tri in ("nom", "age", "matricule"):
        etudiants.sort(key=lambda e: e[tri])
    for i in range(len(etudiants)):
        e = etudiants[i]
        print(i, "-", e["matricule"], e["nom"], e["prenom"], e["age"], "ans", e["filiere"])
    print("Nombre total d'étudiants :", len(etudiants))