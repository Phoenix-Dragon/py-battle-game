from time import sleep as pause
from os import system as clear
from random import randint, choice
from sty import fg

class Interface :
    
    def __init__(self):
        pass

    def starting_game_display (self):
        
        #start of the project
        clear('cls')
        print(fg(255, 255, 255), f'Chargement')
        pause(1)
        clear('cls')
        print(f'[----------] {randint(0, 5)} %')
        pause(1.5)
        clear('cls')
        print(f'[//--------] {randint(15, 25)} %')
        pause(2)
        clear('cls')
        print(f'[/////-----] {randint(50, 60)} %')
        pause(3)
        clear('cls')
        print(f'[////////--] {randint(75, 85)} %')
        pause(2)
        clear('cls')
        print(f'[//////////] 100%')
        pause(2)
        clear('cls')
        print(fg(20, 148, 20), f"Bonjour nouveau joueur,")
        pause(1)
        print(fg(20, 148, 20), f"Ceci est votre jour de chance, vous avez été choisi pour participer")
        pause(1)
        print(fg(20, 148, 20), f"au nouveau programme en réalité augmentée : Gearroyer.")
        pause(1)
        print(fg(20, 148, 20), f"Ce programme a pour objectif de vous mettre à l'épreuve.")
        pause(1)
        print(fg(20, 148, 20), f"Combat, défi, choix cornéliens, tout est représenté pour vous placer dans une position difficile.")
        pause(1)
        input('- [ Entrée ] --> ')
        clear('cls')
        print(fg(20, 148, 20), f" . ")
        pause(1)
        clear('cls')
        pause(1)
        print(fg(20, 148, 20), f" . ")
        pause(1)
        clear('cls')
        pause(1)
        print(fg(20, 148, 20), f" . ")
        pause(1)
        clear('cls')
        pause(1)
        print(fg(177, 0, 191), f'La phase d\'enregistrement va maintenant commencer. ')
        pause(1)

    def character_menu_display (self) -> list[str]:
        print(fg(177, 0, 191), f'Votre pseudonyme')
        first_character_name = input(" >>>  ")
        pause(2) 
        print(fg(177, 0, 191), f'Votre âge')
        first_character_age = input(" >>>  ")
        pause(2)
        print(fg(177, 0, 191), f'Attention, votre classe sera utilisé pour le PVP ou l\'histoire. ')
        print(fg(177, 0, 191), f'Votre classe : ', end = " ")
        print(fg(0, 255, 0), f'> Héro [1] ', end = " ")
        print(fg(255, 0, 0), f'> Barbare [2] ', end = " ")
        print(fg(0, 0, 255), f'> Mage [3] ', end='') 
        print(fg(177, 0, 191), f'')
        first_character_class = input(" >>>  ").strip().lower()
        while first_character_class not in ['1', '2', '3', 'hero', 'héro', 'barbare', 'mage']:
            print(fg(177, 0, 191), f'Votre classe n\'existe pas dans notre base de données')
            first_character_class = input(" >>>  ").strip().lower()
            pause(1)
        return [first_character_name, first_character_age, first_character_class]
    
    def initial_menu_display(self):
        choice = ""
        while choice not in ["2", "3", 'jcj', 'histoire', 'quitter']:
            print(" === MENU ===")
            print("1. JCJ")
            print("2. Mode histoire")
            print("3. Quitter")
            print("Entrer votre choix : ")
            choice = input(" >>>  ").lower().strip()
        if choice in ["1", 'jcj']:
            print("Lancement du mode JCJ...")
        elif choice in ["2", 'histoire']:
            return choice_mode_menu_display()
        elif choice in ['3', 'quitter']:
            print(" >>> Au revoir !")

    def difficulty_menu_display(self):
        choice = ""
        while choice not in ["1", "2", "3", 'facile', 'moyen', 'difficile']:
            print("=== DIFFICULTÉ ===")
            print("1. Facile")
            print("2. Moyen")
            print("3. Difficile")
            print("Entrer votre choix : ")
            choice = input(" >>>  ").lower().strip()
        difficulties = {"1": "Facile", "2": "Moyen", "3": "Difficile"}
        print(f">>> Difficulté choisie : {difficulties[choice]}")
    
    def choice_mode_menu_display (self):
        choice = ""
        while choice not in ["1", "2"]:
            print("=== MODE HISTOIRE ===")
            print("1. Choisir la difficulté")
            print("2. Retour au menu principal")
            print("Entrer votre choix : ")
            choice = input(" >>>  ").lower().strip()
        if choice == "1":
            return difficulty_menu_display()
        elif choice == "2":
            return initial_menu_display()
    
from time import sleep as pause
from os import system as clear
from random import randint, choice
from sty import fg

class Interface:
    
    def __init__(self):
        pass

    def starting_game_display (self):
        clear('cls')
        print(fg(255, 255, 255), f'Chargement')
        pause(1)
        clear('cls')
        print(f'[----------] {randint(0, 5)} %')
        pause(1.5)
        clear('cls')
        print(f'[//--------] {randint(15, 25)} %')
        pause(2)
        clear('cls')
        print(f'[/////-----] {randint(50, 60)} %')
        pause(3)
        clear('cls')
        print(f'[////////--] {randint(75, 85)} %')
        pause(2)
        clear('cls')
        print(f'[//////////] 100%')
        pause(2)
        clear('cls')
        print(fg(20, 148, 20), f"Bonjour nouveau joueur,")
        pause(1)
        print(fg(20, 148, 20), f"Ceci est votre jour de chance, vous avez été choisi pour participer")
        pause(1)
        print(fg(20, 148, 20), f"au nouveau programme en réalité augmentée: Gearroyer.")
        pause(1)
        print(fg(20, 148, 20), f"Ce programme a pour objectif de vous mettre à l'épreuve.")
        pause(1)
        print(fg(20, 148, 20), f"Combat, défi, choix cornélien, tout est représenté pour vous placer dans une position difficile.")
        pause(1)
        print(fg(20, 148, 20), f"La phase d'enregistrement va maintenant commencer.")
        pause(1)

    def initial_menu_display(self):
        choice = ""
        while choice not in ["1", "2", "3"]:
            print("\n=== MENU PRINCIPAL ===")
            print("1. JCJ (Arène 1v1)")
            print("2. Mode Histoire")
            print("3. Quitter")
            choice = input(" >>>  ")
        return choice

    def story_mode_menu_display(self):
        choice = ""
        while choice not in ["1", "2"]:
            print("\n=== MODE HISTOIRE ===")
            print("1. Choisir la difficulté et commencer")
            print("2. Retour au menu principal")
            choice = input(" >>>  ")
        return choice

    def difficulty_menu_display(self):
        choice = ""
        while choice not in ["1", "2", "3"]:
            print("\n=== CHOIX DE DIFFICULTÉ ===")
            print("1. Facile")
            print("2. Moyen")
            print("3. Difficile")
            choice = input(" >>>  ")
        difficulties = {"1": "Facile", "2": "Moyen", "3": "Difficile"}
        print(f">>> Difficulté choisie : {difficulties[choice]}")
        return choice

    # Les autres méthodes de l'interface (comme display_fight_status, etc.) restent inchangées.