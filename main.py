from characters.character import Character
from characters.barbarian import Barbarian
from characters.wizard import Wizard
from enemies.enemy import Enemy
from gears.weapon import Weapon
from gears.armor import Armor
from gears.spell import Spell
from rooms.arena import Arena
from random import randint
from time import sleep as pause
from sty import fg
from os import system  as clear

first_character_class = '0'
element = [['de lumière', 'de glace', 'de feu', 'de ténèbre'], ['de sang, ']]

clear('cls')
print(fg(255, 255, 255), f'Chargement')
pause(1)
print(f'[----------] {randint(0, 5)} %')
pause(1.5)
print(f'[//--------] {randint(15, 25)} %')
pause(2)
print(f'[/////-----] {randint(50, 60)} %')
pause(5)
print(f'[////////--] {randint(75, 85)} %')
pause(3)
print(f'[//////////] 100%')
pause(2)
print(fg(20, 148, 20), f"Bonjour nouveau joueur,")
pause(1)
print(fg(20, 148, 20), f"Ceci est un votre jour de chance, vous avez été choisi pour participer")
pause(1)
print(fg(20, 148, 20), f"au nouveau programme en réalité augmentée : Gearroyer.")
pause(1)
print(fg(20, 148, 20), f"Ce programme a pour objectif de vous mettre à l'épreuve.")
pause(1)
print(fg(20, 148, 20), f"Combat, défi, choix cornélien, tout est représenté pour vous placer dans une position difficile.")
input('---------------')
pause(3)
clear('cls')
print(fg(20, 148, 20), f" . ")
pause(1)
clear('cls')
pause(1)
print(fg(20, 148, 20), f" . ")
pause(1)
clear('cls')
pause(1)
print(fg(20, 148, 20), f" . ")
pause(1)
clear('cls')
pause(1)
print(fg(177, 0, 191), f'La phase d\'enregistrement va maintenant commencer. ')
pause(1)
print(fg(177, 0, 191), f'Votre pseudonyme')
first_character_name = input(" >>>  ")
pause(2) 
print(fg(177, 0, 191), f'Votre âge')
first_character_age = input(" >>>  ")
pause(2)
print(fg(177, 0, 191), f'Attention, votre classe sera utilisé pour le PVP ou l\'histoire. ')
print(fg(177, 0, 191), f'Votre classe : ', end = " ")
print(fg(0, 255, 0), f'>  Héro ', end = " ")
print(fg(255, 0, 0), f'> Barbare ', end = " ")
print(fg(0, 0, 255), f'> Mage ')

while first_character_class in ['hero', 'héro', 'barbare', 'mage']:
    print(fg(177, 0, 191), f'', end = '')
    first_character_class = input(" >>>  ").lower
pause(1)
if first_character_class in ['hero', 'héro'] :
    print(fg(177, 0, 191),f'choisissez votre arme : > Épée > Lance  > Bouclier')
    


# creation character
if first_character_class in ['hero', 'héro'] :
    player_1 = Character(first_character_name, 100, weapon_1, armor_1, speed)
elif first_character_class == 'barbare' :
    player_1 = Barbarian(first_character_name, 100, weapon_1, armor_1, speed)
elif first_character_class == 'mage' :
    player_1 = Wizard(first_character_name, 100, weapon_1, armor_1, spell, 5, 100)


# # Generate armor
# armor_1 = Armor('Déicide', 50, 0)

# # Generate  weapon
# weapon_1 = Weapon('Faux', 10, 0)

# #Generate a spell 
# spell = Spell('Boule de feu', 50, 60)

# # Generate two characters
# player_1 = Wizard('John', 100, weapon_1, armor_1, spell, 5, 80)

# # Generate some enemies
# Enemy1 = Enemy("Marqués du sceau", 5, 10)
# Enemy2 = Enemy("Frappe-fidèle", 5, 10)
# Enemy3 = Enemy("Initié du gear", 5, 10)
# Enemy4 = Enemy("Sentinelle voilés", 10, 20)
# Enemy5 = Enemy("Juge des échos", 10, 20)
# Enemy6 = Enemy("Enchainé sombre", 10, 20)
# Boss = Enemy("Chef et Gardien du gear Ombre", 20, 30)

# battle_1 = Arena(player_1, player_2)
# battle_1.fight()

print(fg(255, 255, 255), f'')