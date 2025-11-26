from characters.character import Character
from characters.barbarian import Barbarian
from characters.wizard import Wizard
from enemies.enemy import Enemy
from gears.weapon import Weapon
from gears.armor import Armor
from gears.spell import Spell
from rooms.arena import Arena
from menus.user_interface import Interface
from random import randint, choice
from time import sleep as pause
from sty import fg
from os import system as clear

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

divine_light = Spell(f'Lumière Divine', randint(15, 20), 20)
cerberus = Spell(f'Invocation de Cerbère', randint(20, 25), 25)
nuclear_bomb = Spell(f'I am atomic', randint(25, 30), 30)
flashing_light = Spell(f'Eblouissement', randint(10, 15), 10)
fire_ball = Spell(f'Invocation Fire Ball',randint(15, 20), 15)
ice_arrows = Spell(f'Flèches de givre', randint(20, 25), 20)
fairy_light = Spell(f'lumière féerique', randint(1, 5), 5)
evil_cat = Spell(f'Invocation méchant Nyan Cat', randint(5, 10), 10)
wind_blades = Spell(f'Lames de vent', randint(10, 15), 15)
black_hole = Spell(f'Trou Noir', randint(100, 185), 100)

all_spells = [
    'divine_light',
    'cerberus',
    'nuclear_bomb',
    'flashing_light',
    'fire_ball',
    'ice_arrows',
    'fairy_light',
    'evil_cat',
    'wind_blades',
    'black_hole'
]    

def spells_choice_generation (all_spells):
    pass

# -> start of the game 
game = Interface() # Generate the game 

game.starting_game_display() # Display the start of the game

first_character = game.character_menu_display() # return list[str]    #Initalizing character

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


# creation character
if first_character[2]  in ['hero', 'héro'] :
    player_1 = Character(first_character[0], 100, first_character_weapon, first_character_armor, )
elif first_character[2]  == 'barbare' :
    player_1 = Barbarian(first_character[0], 100, first_character_weapon, first_character_armor, )
elif first_character[2]  == 'mage' :
    player_1 = Wizard(first_character[0], 100, first_character_weapon, first_character_armor, 10, 100, all_spells)



# # Generate some enemies
# Enemy1 = Enemy("Marqués du sceau", 5, 10)                             ennemy_1 = Character("Marqués du sceau", 100, )
# Enemy2 = Enemy("Frappe-fidèle", 5, 10)                                   ennemy_2 = Character("Frappe-fidèle", 100, )
# Enemy3 = Enemy("Initié du gear", 5, 10)                                   ennemy_3 = Character("Initié du gear", 150, )
# Enemy4 = Enemy("Sentinelle voilés", 10, 20)                             ennemy_4 = Character("Sentinelle voilés", 150, )
# Enemy5 = Enemy("Juge des échos", 10, 20)                              ennemy_5 = Character("Juge des échos", 200, )
# Enemy6 = Enemy("Enchainé sombre", 10, 20)                            ennemy_6 = Character("Enchainé sombre", 200, )
# Boss = Enemy("Chef et Gardien du gear Ombre", 20, 30)         boss = Character("Chef et Gardien du gear Ombre", 500, )

#turn color to white,
print(fg(255, 255, 255), f'')
