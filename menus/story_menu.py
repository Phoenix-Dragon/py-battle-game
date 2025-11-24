from menus.difficulty_menu import Difficulty_menu
from menus.initial_menu import Initial_menu

class Story_menu:
    
    def __init__(self):
        pass

    def menu_display (self):
        choice = ""
        while choice not in ["1", "2"]:
            print("=== MODE HISTOIRE ===")
            print("1. Choisir la difficulté")
            print("2. Retour au menu principal")

            print("Entrer votre choix : ")
            choice = input(" >>>  ")

        if choice == "1":
            Difficulty_menu().menu_display()
        elif choice == "2":
            Initial_menu().menu_display()