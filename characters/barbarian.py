from characters.character import Character

class Barbarian (Character) :
    
    def __init__(self, name, hp, weapon, armor, speed):
        Character.__init__(name, hp, weapon, armor, speed)

    def attack(self, other):
        pass