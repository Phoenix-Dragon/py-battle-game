from characters.character import Character

class Barbarian (Character) :
    
    def __init__(self, name, hp, weapon, armor, speed):
        Character.__init__(name, hp, weapon, armor, speed)

    def attack(self, other):
        print(f'Vous avez infligé {self.weapon.damage} à {other.name}.')
        print(f'Vous êtes un barbare, vous attaquez deux fois !')
        print(f'Vous avez infligé {self.weapon.damage} à {other.name}.')
        return other.damage_taken(self) * 2