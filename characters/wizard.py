from characters.character import Character
from gears.weapon import Weapon
from gears.armor import Armor
from gears.spell import Spell

class Wizard (Character):
    
    def __init__(self, name:str, hp:int, weapon:Weapon, armor:Armor, speed:int, mana:int, spell:list[Spell]):
        Character.__init__(self, name, hp, weapon, armor, speed)
        self.mana = mana
        self.spell = spell
        self.weight = self.weapon.weight + self.armor.weight 
        self.defense = self.armor.defense + self.weapon.defense

    def attack(self, other):
        choice_attack = [ '1', '2', 'physique', 'magique']
        choosen_attack = '0'
        while choosen_attack not in choice_attack :
            print(f'Vous êtes un magicien, vous avez deux choix : physique [1] / magique [2]')
            choosen_attack = input(f'>>> ').lower
            if choosen_attack == 'physique' or choosen_attack == '1':
                return self.physical_attack(other)
            elif choosen_attack == 'magique' or choosen_attack == '2':
                return self.magical_attack(other)
            else : 
                print(f'Votre attaque n\'existe pas ')

    def physical_attack (self, other):
        print(f'Vous avez infligé {self.weapon.damage} à {other.name}.')
        return other.damage_taken(self, self.weapon.damage)
    
    def magical_attack (self, other):
        print(f'Vous avez infligé {self.spell.damage} à {other.name}.')
        return other.damage_taken(self, self.spell.damage)