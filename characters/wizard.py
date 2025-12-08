from characters.character import Character
from random import randint, choice
from gears.weapon import Weapon
from gears.armor import Armor
from gears.spell import Spell

class Wizard(Character):
    def __init__(self, name, hp, weapon, armor, speed, mana, spell, is_player=True):
        super().__init__(name, hp, weapon, armor, speed, is_player)
        self.name_classe = 'mage'
        self.mana = mana
        self.spell = spell 

    def attack(self, other):
        if self.is_player:
            print(f"\nC'est à vous ({self.name}) de jouer.")
            user_choice = ""
            while user_choice not in ['1', '2']:
                print("1. Attaque Physique")
                print("2. Attaque Magique")
                user_choice = input(">>> ")
            
            if user_choice == '1':
                self.physical_attack(other)
            elif user_choice == '2':
                self.magical_attack(other)
        else:
            print(f"\nC'est au tour de {self.name} (Ennemi)...")
            if self.mana > 10 and randint(1, 10) <= 7:
                self.magical_attack(other)
            else:
                self.physical_attack(other)

    def physical_attack(self, other):
        print(f"-> {self.name} donne un coup de bâton !")
        other.damage_taken(self, self.weapon.damage)
    
    def magical_attack(self, other):
        if self.is_player:
            print("\nQuel sort voulez-vous lancer ?")
            for index, spell in enumerate(self.spell):
                print(f"{index + 1}. {spell.name} (Dégâts: {spell.damage}, Mana: {spell.mana_cost})")
            try:
                choice_spell = int(input(">>> ")) - 1
                selected_spell = self.spell[choice_spell]
                self._cast_spell(selected_spell, other)
            except (ValueError, IndexError):
                print("Action annulée, frappe physique par défaut.")
                self.physical_attack(other)
        else:
            affordable_spells = [s for s in self.spell if s.mana_cost <= self.mana]
            if affordable_spells:
                selected_spell = choice(affordable_spells)
                self._cast_spell(selected_spell, other)
            else:
                print(f"{self.name} essaie de lancer un sort mais manque de mana !")
                self.physical_attack(other)

    def _cast_spell(self, spell, other):
        """Internal method to avoid repeating code"""
        self.mana -= spell.mana_cost
        print(f"-> {self.name} incante {spell.name} !")
        other.damage_taken(self, spell.damage)