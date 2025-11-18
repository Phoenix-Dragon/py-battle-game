class Armor: 
    def __init__(self, name, defense):
        self.name = name
        self.defense = defense

armure_de_ronce = Armor("Armure qui pic",15)

print(armure_de_ronce.name)
print(armure_de_ronce.defense)

armure_de_beton = Armor("Armure en béton qui détonne",35)

print(armure_de_beton.name)
print(armure_de_beton.defense)
