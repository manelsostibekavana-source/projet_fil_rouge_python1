# Module statistiques : statistiques de la classe

from notes import calculer_moyenne


def statistiques_classe(etudiants):
    """Affiche les statistiques de la classe."""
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