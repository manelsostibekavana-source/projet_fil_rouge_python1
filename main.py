# Partie 1 : 

matricule_existant = "ETU001"   
print("--- Nouvel étudiant ---")
matricule = input("Matricule : ").strip().upper()
nom = input("Nom : ").strip().upper()
prenom = input("Prénom : ").strip().capitalize()
age_saisi = input("Âge : ").strip()
filiere = input("Filière : ").strip()

if not age_saisi.isdigit():
    print("Erreur : l'âge doit être un nombre entier.")
else:
    age = int(age_saisi)         
    if age < 16:
        print("Erreur : l'âge doit être supérieur ou égal à 16 ans.")
    elif matricule == matricule_existant:
        print("Erreur : le matricule", matricule, "existe déjà.")
    else:
        print("Étudiant enregistré avec succès !")
        print("\n--- Résumé ---")
        print(f"Matricule : {matricule}")
        print(f"Nom       : {nom}")
        print(f"Prénom    : {prenom}")
        print(f"Âge       : {age} ans")
        print(f"Filière   : {filiere}")

# Partie 2 : 

matricule_existant = "ETU001"

choix = ""
while choix != "7":

    print("      GESTION DES ETUDIANTS")
    print("=" * 40)
    print("1. Ajouter un étudiant")
    print("2. Afficher les étudiants")
    print("3. Rechercher un étudiant")
    print("4. Enregistrer les notes")
    print("5. Afficher le bulletin d'un étudiant")
    print("6. Afficher les statistiques")
    print("7. Quitter")

    choix = input("Votre choix : ").strip()

    if choix == "1":
        print("\n--- Nouvel étudiant ---")
        matricule = input("Matricule : ").strip().upper()
        nom = input("Nom : ").strip().upper()
        prenom = input("Prénom : ").strip().capitalize()
        age_saisi = input("Âge : ").strip()
        filiere = input("Filière : ").strip()

        if not age_saisi.isdigit():
            print("Erreur : l'âge doit être un nombre entier.")
        elif int(age_saisi) < 16:
            print("Erreur : l'âge doit être supérieur ou égal à 16 ans.")
        elif matricule == matricule_existant:
            print("Erreur : le matricule", matricule, "existe déjà.")
        else:
            age = int(age_saisi)
            print("Étudiant enregistré avec succès !")
            print(f"Résumé : {matricule} | {nom} {prenom} | {age} ans | {filiere}")
    elif choix in ("2", "3", "4", "5", "6"):
        print("Fonctionnalité à venir.")
    elif choix == "7":
        print("Au revoir !")
    else:
        print("Choix invalide, entrez un nombre de 1 à 7.")
