from characters.character import Character
from gears.weapon import Weapon
from gears.armor import Armor

class Barbarian (Character) :
    
    def __init__(self, name, hp, weapon, armor, speed, is_player = True) :
        super().__init__(name, hp, weapon, armor, speed, is_player)
        self.name_class = 'barbare'
        self.weight = self.weapon.weight + self.armor.weight 
        self.defense = self.armor.defense + self.weapon.defense

    def __str__(self):
        return (f"--- {self.name} ({self.name_class}) ---\n"
                    f"PV: {self.hp:.2f} | Vitesse: {self.speed}\n"
                    f"Arme: {self.weapon.name} (Dmg: {self.weapon.damage})\n"
                    f"Armure: {self.armor.name} (Def: {self.armor.defense})")

    def attack(self, other):
            print(f"--- {self.name} (Barbare) se déchaîne ! (Double attaque) ---")
            other.damage_taken(self, self.weapon.damage)
            if other.is_alive:
                other.damage_taken(self, self.weapon.damage)