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

def generate_character () -> list[str]:
    # Name choice
    print(fg(177, 0, 191), f'Votre pseudonyme')
    first_character_name = input(" >>>  ")
    pause(2) 

    # Age choice
    print(fg(177, 0, 191), f'Votre âge')
    first_character_age = input(" >>>  ")
    pause(2)

    # Class choice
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
    return [first_character_name, first_character_age, first_character_class]

# Weapon choice
def hero_weapon_choice () -> Weapon:
    element = ['lumière', 'glace', 'feu', 'ténèbre', 'sang', 'foudre']
    weapon_sword = f'Épée de {choice(element)}'
    weapon_spear = f'Lance de {choice(element)}'
    weapon_dagger = f'Dagues de {choice(element)}'
    print(fg(177, 0, 191),f'Choisissez votre arme : > {weapon_sword} [1]  > {weapon_spear} [2]  > {weapon_dagger} [3]')
    print(fg(177, 0, 191), f'Entrer le numéro')
    first_character_weapon_name = input(" >>>  ").strip()
    while first_character_weapon_name not in [ '1', '2', '3'] :
        print(fg(177, 0, 191), f'Votre choix n\'est pas dans la liste')
        print(fg(177, 0, 191), f' Entrer le numéro')
        first_character_weapon_name = input(" >>>  ").strip()
    if first_character_weapon_name == '1':
        return Weapon(first_character_weapon_name, randint(30, 50), randint(30, 50), 0)
    elif first_character_weapon_name == '2':
        return Weapon(first_character_weapon_name, randint(20, 40), randint(20, 40), 0)
    else :
        return Weapon(first_character_weapon_name, randint(10, 30), randint(5, 15), 0)

def barbarian_weapon_choice () -> Weapon:
    element = ['lumière', 'glace', 'feu', 'ténèbre', 'sang', 'foudre']
    weapon_hammer = f'Marteau de {choice(element)}'
    weapon_axe = f'Hache de {choice(element)}'
    weapon_shield = f'Bouclier de {choice(element)}'
    print(fg(177, 0, 191),f'choisissez votre arme : > {weapon_hammer} [1]  > {weapon_axe} [2]  > {weapon_shield} [3] ')
    print(fg(177, 0, 191), f'Entrer le numéro')
    first_character_weapon_name = input(" >>>  ").strip()
    while first_character_weapon_name not in [ '1', '2', '3'] :
        print(fg(177, 0, 191), f'Votre choix n\'est pas dans la liste')
        print(fg(177, 0, 191), f' Entrer le numéro')
        first_character_weapon_name = input(" >>>  ").strip()
    if first_character_weapon_name == '1':
        return Weapon(first_character_weapon_name, randint(50, 70), randint(50, 70), 0)
    elif first_character_weapon_name == '2':
        return Weapon(first_character_weapon_name, randint(50, 70), randint(50, 70), 0)
    else :
        return Weapon(first_character_weapon_name, randint(30, 50), randint(60, 80), 20)

def wizard_weapon_choice () -> Weapon:
    element = ['lumière', 'glace', 'feu', 'ténèbre', 'sang', 'foudre']
    weapon_wand = f'Baton de {choice(element)}'
    weapon_book = f'Grimoire de {choice(element)}'
    weapon_scepter = f'Sceptre de {choice(element)} '
    print(fg(177, 0, 191),f'choisissez votre arme : > {weapon_wand} [1]  > {weapon_book} [2]  > {weapon_scepter} [3] ')
    print(fg(177, 0, 191), f'Entrer le numéro')
    first_character_weapon_name = input(" >>>  ").strip()
    while first_character_weapon_name not in [ '1', '2', '3'] :
        print(fg(177, 0, 191), f'Votre choix n\'est pas dans la liste')
        print(fg(177, 0, 191), f' Entrer le numéro')
        first_character_weapon_name = input(" >>>  ").strip()
    if first_character_weapon_name == '1':
        return Weapon(first_character_weapon_name, randint(5, 15), randint(5, 15), 0)
    elif first_character_weapon_name == '2':
        return Weapon(first_character_weapon_name, randint(3, 7), randint(5, 15), 0)
    else :
        return Weapon(first_character_weapon_name, randint(5, 15), randint(5, 15), 0)

def armor_choice () -> Armor:
    element = ['béton qui détonne', 'ronce', 'fer', 'pierre', 'sang', 'muscle']
    armor_1 = f'Armure de {choice(element)}'
    armor_2 = f'Armure de {choice(element)}'
    print(fg(177, 0, 191),f'Choisissez votre armure : > {armor_1} [1]  > {armor_2} [2]')
    print(fg(177, 0, 191), f'Entrer le numéro')
    first_character_armor_name = input(" >>>  ").strip()
    while first_character_armor_name not in [ '1', '2'] :
        print(fg(177, 0, 191), f'Votre choix n\'est pas dans la liste')
        print(fg(177, 0, 191), f' Entrer le numéro')
        first_character_armor_name = input(" >>>  ").strip()
    if first_character_armor_name == '1':
        return Armor(armor_1, randint(25, 50), randint(15, 25))
    else :
        return Armor(armor_2, randint(25, 50), randint(15, 25))
    
spells = []
#     divine_light = Spell(f'Lumière Divine', randint(15, 20), );
#     cerberus = Spell(f'Invocation de Cerbère', randint(20, 25));
#     nuclear_bomb = Spell(f'I am atomic', randint(25, 30));
#     flashing_light = Spell(f'Eblouissement', randint(10, 15));
#     fire_ball = Spell(f'Invocation Fire Ball',randint(15, 20) );
#     ice_arrows = Spell(f'Flèches de givre', randint(20, 25));
#     fairy_light = Spell(f'lumière féerique', randint(1, 5));
#     evil_cat = Spell(f'Invocation méchant Nyan Cat', randint(5, 10));
#     wind_blades = Spell(f'Lames de vent', randint(10, 15));
#     black_hole = Spell(f'Trou Noir', randint(100, 185), 100)
    
#     # growing_dick_clito = Spell(f'Extension du territoire : infinite backshot (in ur ass or pussy which one u prefer)', randint(10, 20), 100)
# ]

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
print(fg(20, 148, 20), f"Ceci est votre jour de chance, vous avez été choisi pour participer")
pause(1)
print(fg(20, 148, 20), f"au nouveau programme en réalité augmentée : Gearroyer.")
pause(1)
print(fg(20, 148, 20), f"Ce programme a pour objectif de vous mettre à l'épreuve.")
pause(1)
print(fg(20, 148, 20), f"Combat, défi, choix cornéliens, tout est représenté pour vous placer dans une position difficile.")
pause(1)
input('- [ Entrée ] --> ')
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

#  Initalizing character
first_character = generate_character()

# Weapon choice
if first_character[2] in ['hero', 'héro', '1'] :
    first_character_weapon = hero_weapon_choice()
elif first_character[2] in ['barbare', '2'] :
    first_character_weapon = barbarian_weapon_choice()
elif first_character[2] == ['mage', '3'] :
    first_character_weapon = wizard_weapon_choice()
    
# Armor choice
if first_character[2] in ['hero', 'héro', '1'] :
    first_character_armor = armor_choice()
elif first_character[2] in ['barbare', '2'] :
    first_character_armor = armor_choice()
elif first_character[2] == ['mage', '3'] :
    first_character_armor = armor_choice()


first_character = Character(first_character[1], 100, first_character_weapon, )

# creation character
if first_character[3]  in ['hero', 'héro'] :
    player_1 = Character(first_character[0], 100, first_character_weapon, first_character_armor, )
elif first_character[3]  == 'barbare' :
    player_1 = Barbarian(first_character[0], 100, first_character_weapon, first_character_armor, )
elif first_character[3]  == 'mage' :
    player_1 = Wizard(first_character[0], 100, first_character_weapon, first_character_armor, spells, , 100)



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
