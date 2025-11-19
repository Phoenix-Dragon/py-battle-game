from characters.character import Character

class Barbarian (Character) :
    
    def __init__(self, name:str, hp:int, weapon:object, armor:object, speed:int):
        Character.__init__(self, name, hp, weapon, armor, speed)

    def attack(self, other):
        print(f'Vous avez infligé {self.weapon.damage} à {other.name}.')
        print(f'Vous êtes un barbare, vous attaquez deux fois !')
        print(f'Vous avez infligé {self.weapon.damage} à {other.name}.')
        return other.damage_taken(self) * 2