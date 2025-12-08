from gears.weapon import Weapon
from gears.armor import Armor

class Character :

    def __init__ (self, name:str, hp:int, weapon:Weapon, armor:Armor, speed:int):
        self.name = name
        self.hp = hp
        self.weapon = weapon
        self.armor = armor
        self.speed = speed
        self.name_class = 'héro'
        self.weight = self.weapon.weight + self.armor.weight 
        self.defense = self.armor.defense + self.weapon.defense
        self.is_alive = True
        self.is_character = True
        self.status = 'normal'

    def __str__(self):
        return (f"--- {self.name} ({self.name_class}) ---\n"
                f"PV: {self.hp:.2f} | Vitesse: {self.speed}\n"
                f"Arme: {self.weapon.name} (Dmg: {self.weapon.damage})\n"
                f"Armure: {self.armor.name} (Def: {self.armor.defense})")
    
    def damage_taken(self, other, damage_send):
        raw_damage = damage_send * ((100 - self.defense) / 100)
        final_damage = round(raw_damage, 2)
        self.hp -= final_damage
        self.hp = round(self.hp, 2)
        print(f"{self.name} a subi {final_damage} de dégâts")
        if self.hp <= 0:
            self.hp = 0
            self.is_alive = False
    
    def attack(self, other):
        potential_dmg = self.weapon.damage * ((100 - other.defense) / 100)
        return other.damage_taken(self, self.weapon.damage)
    
    def status_change (self, status_change):
        self.status = status_change

    def attack_pnj_choice (self, other):
        return self.attack(other)

