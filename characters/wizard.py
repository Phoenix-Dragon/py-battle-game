from characters.character import Character
from gears.weapon import Weapon
from gears.armor import Armor
from gears.spell import Spell

class Wizard(Character):
    def __init__(self, name:str, hp:int, weapon:Weapon, armor:Armor, speed:int, mana:int, spell:list[Spell]):
        super().__init__(name, hp, weapon, armor, speed)
        self.name_class = 'mage'
        self.mana = mana
        self.spell = spell
        self.weight = self.weapon.weight + self.armor.weight 
        self.defense = self.armor.defense + self.weapon.defense


    def __str__(self):
        base_info = super().__str__()
        spells_str = ", ".join([spell.name for spell in self.spell])
        return f"{base_info}\nMana: {self.mana}\nSorts: {spells_str}"

    def attack(self, other):
        print(f"\nC'est à {self.name} de jouer.")
        choice = ""
        while choice not in ['1', '2']:
            print("1. Attaque Physique")
            print("2. Attaque Magique")
            choice = input(">>> ")
        
        if choice == '1':
            self.physical_attack(other)
        elif choice == '2':
            self.magical_attack(other)

    def physical_attack(self, other):
            print(f"-> {self.name} donne un coup de bâton !")
            other.damage_taken(self, self.weapon.damage)

    def magical_attack(self, other):
        print("\nQuel sort voulez-vous lancer ?")
        for index, spell in enumerate(self.spell):
            print(f"{index + 1}. {spell.name} (Dégâts: {spell.damage}, Mana: {spell.mana_cost})")
        
        try:
            choice = int(input(">>> ")) - 1
            selected_spell = self.spell[choice]
            if self.mana >= selected_spell.mana_cost:
                self.mana -= selected_spell.mana_cost
                print(f"-> {self.name} incante {selected_spell.name} !")
                other.damage_taken(self, selected_spell.damage)
            else:
                print("Pas assez de mana ! Vous attaquez physiquement.")
                self.physical_attack(other)
        except (ValueError, IndexError):
            print("Raté ! Vous attaquez physiquement.")
            self.physical_attack(other)