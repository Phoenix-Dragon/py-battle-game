from time import sleep as pause
from random import randint

class Arena:
    
    def __init__(self, first_character, second_character):
        self.first_character = first_character
        self.second_character = second_character

    def fight(self):
        print("\n" + "=" * 30)
        print(" L'ARÈNE VOUS OUVRE SES PORTES ")
        print("=" * 30)
        print(f"COMBATTANT 1 :\n{self.first_character}")
        print("-" * 15)
        print(f"COMBATTANT 2 :\n{self.second_character}")
        print("=" * 30 + "\n")
        input("Appuyez sur [Entrée] pour commencer le combat...")
        round_counter = 1
        while self.first_character.is_alive and self.second_character.is_alive:
            print(f"\n--- ROUND {round_counter} ---")
            if self.first_character.speed >= self.second_character.speed:
                p1, p2 = self.first_character, self.second_character
            else:
                p1, p2 = self.second_character, self.first_character

            p1.attack(p2)
            if not p2.is_alive: break 
            print("...")
            pause(0.5)
            p2.attack(p1)
            self.print_results()
            
            if self.first_character.is_alive and self.second_character.is_alive:
                input("\n>>> Appuyez sur [Entrée] pour le round suivant...")
                # system('cls')
            round_counter += 1
        self.announce_winner()

    def print_results(self):
        print(f"\n[État] {self.first_character.name}: {self.first_character.hp:.2f} HP")
        print(f"[État] {self.second_character.name}: {self.second_character.hp:.2f} HP")

    def announce_winner(self):
        print("\n" + "*"*30)
        if self.first_character.is_alive:
            print(f"VICTOIRE ! {self.first_character.name} remporte le combat !")
            print(f"Il lui reste {self.first_character.hp:.2f} PV.")
        else:
            print(f"DÉFAITE... {self.first_character.name} est tombé au combat.")
            print(f"{self.second_character.name} l'emporte avec {self.second_character.hp:.2f} PV restants.")
        print("*"*30 + "\n")
        input("Appuyez sur [Entrée] pour quitter l'arène.")