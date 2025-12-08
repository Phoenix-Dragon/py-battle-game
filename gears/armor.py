class Armor :
    
    def __init__(self, name:str, defense:int, weight:int):
        self.name = name
        self.defense = defense
        self.weight = weight
    
    def __str__(self):
        return f"{self.name} (Défense: {self.defense}, Poids: {self.weight})"
