from characters.character import Character

class Wizard (Character):
    
    def __init__(self, name, hp, weapon, armor, speed, mana):
        Character.__init__(name, hp, weapon, armor, speed)
        self.mana = mana
    
    def attack(self, other):
        pass

    