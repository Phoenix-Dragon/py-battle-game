from characters.character import Character
from gears.weapon import Weapon
from gears.armor import Armor

class Barbarian (Character) :
    
    def __init__(self, name:str, hp:int, weapon:Weapon, armor:Armor, speed:int):
        Character.__init__(self, name, hp, weapon, armor, speed)
        self.weight = self.weapon.weight + self.armor.weight 
        self.defense = self.armor.defense + self.weapon.defense

    def attack(self, other):
        print(f'Vous avez infligé {self.weapon.damage} à {other.name}.')
        print(f'Vous êtes un barbare, vous attaquez deux fois !')
        print(f'Vous avez infligé {self.weapon.damage} à {other.name}.')
        return other.damage_taken(self) * 2