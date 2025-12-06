class Weapon :
    
    def __init__(self, name:str, damage:int, weight:int, defense:int):
        self.name = name
        self.damage = damage
        self.weight = weight
        self.defense = defense
    
    def __str__(self):
        return f"{self.name} (Dégâts: {self.damage}, Poids: {self.weight})"
