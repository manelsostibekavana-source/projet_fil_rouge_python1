# Module menu : affichage du menu et boucle principale

from etudiants import ajouter_etudiant, afficher_etudiants, demander_etudiant
from notes import saisir_notes, generer_bulletin
from statistiques import statistiques_classe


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


def lancer_menu(etudiants):
    """Boucle du menu : tourne jusqu'à ce que l'utilisateur choisisse 7."""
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