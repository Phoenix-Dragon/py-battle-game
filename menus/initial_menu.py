class Initial_menu:
    def __init__ (self):
        pass

    def menu_display(self):
        choice = ""
        while choice not in ["1", "2", "3"]:
            print("\n=== MENU PRINCIPAL ===")
            print("1. JCJ (Arène 1v1)")
            print("2. Mode Histoire")
            print("3. Quitter")
            choice = input(" >>>  ")

        return choice