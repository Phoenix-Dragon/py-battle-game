from random import randint

class Enemy :

    def __init__(self, name, min_damage, max_damage):
        self.name = name
        self.damage_min = min_damage
        self.damage_max = max_damage

    def give_damage_min(self) :
        return self.damage_min

    def give_damage_max(self) :
        return self.damage_max

    def give_damage(self) :
        return randint(self.damage_min, self.damage_max)
