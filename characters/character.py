from gears.weapon import Weapon
from gears.armor import Armor

class Character :

    def __init__ (self, name:str, hp:int, weapon:Weapon, armor:Armor, speed:int):
        self.name = name
        self.hp = hp
        self.weapon = weapon
        self.armor = armor
        self.speed = speed
        self.weight = self.weapon.weight + self.armor.weight 
        self.defense = self.armor.defense + self.weapon.defense
        self.is_alive = True
        self.status = 'normal'

    def __str__(self):
        return (f"--- {self.name} ---\n"
                f"PV: {self.hp} | Vitesse: {self.speed}\n"
                f"Arme: {self.weapon}\n"
                f"Armure: {self.armor}")
    
    def damage_taken(self, other, damage_send):
        self.hp -= damage_send * ((100 - self.defense) / 100)
        print(f'{self.name} a subit {damage_send * ((100 - self.defense) / 100)} de dégats')
        if self.hp <= 0 :
            self.is_alive = False
    
    def attack(self, other):
        print(f'Vous avez infligé {self.weapon.damage  * ((100 - other.defense) / 100)} à {other.name}.')
        return other.damage_taken(self, self.weapon.damage)

    def status_change (self, status_change):
        self.status = status_change

    def attack_pnj_choice (self, other):
        return self.attack(other)