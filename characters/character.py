class Character :

    def __init__ (self, name:str, hp:int, weapon:object, armor:object, speed:int):
        self.name = name
        self.hp = hp
        self.weapon = weapon
        self.armor = armor
        self.speed = speed
        self.is_alive = True
        self.status = 'normal'
    
    def damage_taken(self, other): 
        self.hp -= other.weapon.damage
        print(f'{self.name} a subit {other.weapon.damage} de dégats')
        print(f'{self.name} a maintenant {self.hp} PV')
    
    def attack(self, other):
        print(f'Vous avez infligé {self.weapon.damage} à {other.name}.')
        return other.damage_taken(self)