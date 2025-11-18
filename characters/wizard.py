from characters.character import Character
from gears.spell import Spell

class Wizard (Character):
    
    def __init__(self, name:str, hp:int, weapon:object, armor:object, speed:int, mana:int):
        Character.__init__(name, hp, weapon, armor, speed)
        self.mana = mana

    
    def attack(self, other):
        choice_attack = [ 1, 2, 'physique', 'magique']
        while choosen_attack not in choice_attack:
            print(f'Vous êtes un magicien, vous avez deux choix : physique [1] / magique [2]')
            choosen_attack = input(f'>>> ').lower
            if choosen_attack == 'physique' or choosen_attack == 1:
                self.hp -= other.weapon.damage
                print(f'{self.name} a subit {other.weapon.damage} de dégats')
                print(f'{self.name} a maintenant {self.hp} PV')
            else :
                self.hp -= other.spell.damage
                print(f'{self.name} a subit {other.weapon.damage} de dégats')
                print(f'{self.name} a maintenant {self.hp} PV') 
            