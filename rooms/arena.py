from time import sleep as pause
from random import randint

class Arena:
    def __init__(self, first_character, second_character):
        self.first_character = first_character
        self.second_character = second_character

    def fight(self):
        print("\n" + "="*30)
        print(" L'ARÈNE VOUS OUVRE SES PORTES ")
        print("="*30)
        print(f"COMBATTANT 1 :\n{self.first_character}")
        print("-" * 15)
        print(f"COMBATTANT 2 :\n{self.second_character}")
        print("="*30 + "\n")
        pause(2)

        # Tant que les deux sont vivants
        while self.first_character.is_alive and self.second_character.is_alive:
            
            # Logique d'initiative simplifiée pour la lisibilité
            # On détermine qui attaque en premier selon la vitesse
            if self.first_character.speed >= self.second_character.speed:
                attacker, defender = self.first_character, self.second_character
            else:
                attacker, defender = self.second_character, self.first_character
            
            # Tour de l'attaquant
            attacker.attack(defender)
            self.print_results() # Affichage demandé par le PDF
            pause(1)
            
            if not defender.is_alive: break # Si le défenseur meurt, fin du combat

            # Riposte du défenseur
            defender.attack(attacker)
            self.print_results() # Affichage demandé par le PDF
            pause(1)

        self.announce_winner()

    def print_results(self):
        """Affiche l'état actuel des combattants comme demandé dans le PDF."""
        print("\n--- Bilan du round ---")
        print(f"{self.first_character.name}: {max(0, self.first_character.hp)} HP")
        print(f"{self.second_character.name}: {max(0, self.second_character.hp)} HP")
        print("----------------------\n")

    def announce_winner(self):
        if self.first_character.is_alive:
            print(f"VICTOIRE ! {self.first_character.name} a remporté le combat !")
        else:
            print(f"DÉFAITE... {self.first_character.name} est tombé au combat.")