from characters.character import Character
from characters.barbarian import Barbarian
from characters.wizard import Wizard
from enemies.enemy import Enemy
from gears.weapon import Weapon
from gears.armor import Armor
from gears.spell import Spell
from rooms.arena import Arena
from random import randint, choice
from time import sleep as pause
from sty import fg
from os import system as clear

#start of the project
clear('cls')
print(fg(255, 255, 255), f'Chargement')
pause(1)
clear('cls')
print(f'[----------] {randint(0, 5)} %')
pause(1.5)
clear('cls')
print(f'[//--------] {randint(15, 25)} %')
pause(2)
clear('cls')
print(f'[/////-----] {randint(50, 60)} %')
pause(3)
clear('cls')
print(f'[////////--] {randint(75, 85)} %')
pause(2)
clear('cls')
print(f'[//////////] 100%')
pause(2)
clear('cls')
print(fg(20, 148, 20), f"Bonjour nouveau joueur,")
pause(1)
print(fg(20, 148, 20), f"Ceci est un votre jour de chance, vous avez été choisi pour participer")
pause(1)
print(fg(20, 148, 20), f"au nouveau programme en réalité augmentée : Gearroyer.")
pause(1)
print(fg(20, 148, 20), f"Ce programme a pour objectif de vous mettre à l'épreuve.")
pause(1)
print(fg(20, 148, 20), f"Combat, défi, choix cornéliens, tout est représenté pour vous placer dans une position difficile.")
pause(1)
input('- [ Entrée ] ---> ')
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

# Name choice
print(fg(177, 0, 191), f'Votre pseudonyme')
first_character_name = input(" >>>  ")
pause(2) 

# Age choice
print(fg(177, 0, 191), f'Votre âge')
first_character_age = input(" >>>  ")
pause(2)

# class choice
print(fg(177, 0, 191), f'Attention, votre classe sera utilisé pour le PVP ou l\'histoire. ')
print(fg(177, 0, 191), f'Votre classe : ', end = " ")
print(fg(0, 255, 0), f'>  Héro [1] ', end = " ")
print(fg(255, 0, 0), f'> Barbare [2] ', end = " ")
print(fg(0, 0, 255), f'> Mage [3] ', end='') 
print(fg(177, 0, 191), f'')
first_character_class = input(" >>>  ").strip().lower()
while first_character_class not in ['1', '2', '3', 'hero', 'héro', 'barbare', 'mage']:
    print(fg(177, 0, 191), f'Votre classe n\'existe pas dans notre base de données')
    first_character_class = input(" >>>  ").strip().lower()
    pause(1)

# Weapon choice
element = ['lumière', 'glace', 'feu', 'ténèbre', 'sang', 'foudre']
if first_character_class in ['hero', 'héro', '1'] :
    print(fg(177, 0, 191),f'choisissez votre arme : > Épée de {choice(element)} [1]  > Lance de {choice(element)} [2]  > Dagues de {choice(element)} [3]')
    print(fg(177, 0, 191), f' Entrer le numéro')
    first_character_weapon_name = input(" >>>  ").strip()
    while first_character_weapon_name not in [ '1', '2', '3'] :
        print(fg(177, 0, 191), f'Votre choix n\'est pas dans la liste')
        print(fg(177, 0, 191), f' Entrer le numéro')
        first_character_weapon_name = input(" >>>  ").strip()
    if first_character_weapon_name == '1':
        pass
    elif first_character_weapon_name == '2':
        pass
    else :
        pass


elif first_character_class in ['barbare', '2'] :
    print(fg(177, 0, 191),f'choisissez votre arme : > Marteau de {choice(element)}  > Masse de {choice(element)}  > Bouclier de {choice(element)} ')
    first_character_weapon_name = input(" >>>  ").strip().lower()


elif first_character_class == ['mage', '3'] :
    print(fg(177, 0, 191),f'choisissez votre arme : > Baton de {choice(element)}  > Grimoire de {choice(element)}  > Sceptre de {choice(element)} ')
    first_character_weapon_name = input(" >>>  ").strip().lower()


first_character_weapon = Weapon(first_character_weapon_name, )
# # creation character
# if first_character_class in ['hero', 'héro'] :
#     player_1 = Character(first_character_name, 100, first_character_weapon, first_character_armor, speed)
# elif first_character_class == 'barbare' :
#     player_1 = Barbarian(first_character_name, 100, first_character_weapon, first_character_armor, speed)
# elif first_character_class == 'mage' :
#     player_1 = Wizard(first_character_name, 100, first_character_weapon, first_character_armor, spell, speed, mana)



# # Generate some enemies
# Enemy1 = Enemy("Marqués du sceau", 5, 10)
# Enemy2 = Enemy("Frappe-fidèle", 5, 10)
# Enemy3 = Enemy("Initié du gear", 5, 10)
# Enemy4 = Enemy("Sentinelle voilés", 10, 20)
# Enemy5 = Enemy("Juge des échos", 10, 20)
# Enemy6 = Enemy("Enchainé sombre", 10, 20)
# Boss = Enemy("Chef et Gardien du gear Ombre", 20, 30)

#turn color to white,
print(fg(255, 255, 255), f'')
