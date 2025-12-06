class Spell :

    def __init__(self, name:str, damage:int, mana_cost:int):
        self.name = name
        self.damage = damage
        self.mana_cost = mana_cost

    def __str__(self):
        return f"{self.name} (Dégâts: {self.damage}, Coût Mana: {self.mana_cost})"