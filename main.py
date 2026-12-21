

from menu import lancer_menu
from notes import moyenne_trois_notes

etudiants = []   # liste de tous les étudiants

if __name__ == "__main__":
    print("Test lambda (15, 12, 16) :", round(moyenne_trois_notes(15, 12, 16), 2))
    lancer_menu(etudiants)