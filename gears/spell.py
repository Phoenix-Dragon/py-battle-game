class Spell :

    def __init__(self, name:str, damage:int, mana_cost:int, cooldown:int):
        self.name = name
        self.damage = damage
        self.mana_cost = mana_cost
        self.cooldown = cooldown    # by number of turn

