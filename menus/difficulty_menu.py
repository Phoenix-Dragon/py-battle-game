class Difficulty_menu:
    
    def __init__(self) :
        pass

    def menu_display(self):
        choice = ""
        while choice not in ["1", "2", "3"]:
            print("=== DIFFICULTÉ ===")
            print("1. Facile")
            print("2. Moyen")
            print("3. Difficile")

            print("Entrer votre choix : ")
            choice = input(" >>>  ")
        difficulties = {"1": "Facile", "2": "Moyen", "3": "Difficile"}
        print(f">>> Difficulté choisie : {difficulties[choice]}")