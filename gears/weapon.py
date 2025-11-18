class Weapon :
    
    def __init__(self, name, damage):
        self.name = name
        self.damage = damage

epee_foudroyante = Weapon("Epee qui foudroie", 25)

print(epee_foudroyante.name)
print(epee_foudroyante.damage)


masse_qui_fracasse = Weapon("Masse qui fracasse", 35)

print(masse_qui_fracasse.name)
print(masse_qui_fracasse.damage)

bague_dague = Weapon("Bague dague",15)

print(bague_dague.name)
print(bague_dague.damage)

arc_tac = Weapon("Arc tac",15)

print(arc_tac.name)
print(arc_tac.damage)

sceptre_petre = Weapon("Scpetre pètre",20)

print(sceptre_petre.name)
print(sceptre_petre.damage)