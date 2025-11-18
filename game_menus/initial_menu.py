class initial_menu:
    def __init__ (self):
        pass

    def afficher(self):
        choix = ""
        while choix not in [1, 2, 3, 'JCJ', 'Histoire', 'Quitter']:
        
            print(" === MENU ===")
            print("1. JCJ")
            print("2. Mode histoire")
            print("3. Quitter")

            choix = input("Entrer votre choix : ")
            

