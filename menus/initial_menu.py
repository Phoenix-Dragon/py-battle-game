from menus.story_menu import Story_menu

class Initial_menu:
    
    def __init__ (self):
        pass

    def menu_display(self):
        choice = ""
        while choice not in ["1", "2", "3", 'JCJ', 'Histoire', 'Quitter']:
        
            print(" === MENU ===")
            print("1. JCJ")
            print("2. Mode histoire")
            print("3. Quitter")

            print("Entrer votre choix : ")
            choice = input(" >>>  ")

        if choice == "1":
            print("Lancement du mode JCJ...")
        elif choice == "2":
            Story_menu().menu_display()
        elif choice == "3":
            print(" >>> Au revoir !")