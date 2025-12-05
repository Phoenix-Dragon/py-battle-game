from random import randint, sample, choice
from sty import fg
from os import system as clear
from time import sleep as pause

# Imports selon l'arborescence
from characters.character import Character
from characters.barbarian import Barbarian
from characters.wizard import Wizard
from gears.weapon import Weapon
from gears.armor import Armor
from gears.spell import Spell
from rooms.arena import Arena
from menus.user_interface import Interface
from menus.initial_menu import Initial_menu


def generate_random_weapon(category):
    """Génère une arme aléatoire selon la catégorie."""
    elements = ['lumière', 'glace', 'feu', 'ténèbre', 'sang', 'foudre']
    element = choice(elements)
    
    if category == 'hero':
        names = [f'Épée de {element} [1]', f'Lance de {element} [2]', f'Dagues de {element} [3]']
        stats = [(35, 40), (30, 30), (20, 10)] 
    elif category == 'barbare':
        names = [f'Marteau de {element} [1]', f'Hache de {element} [2]', f'Bouclier de {element} [3]']
        stats = [(60, 60), (60, 60), (40, 70)] 
    elif category == 'mage':
        names = [f'Baton de {element} [1]', f'Grimoire de {element} [2]', f'Sceptre de {element} [3]']
        stats = [(10, 10), (5, 5), (10, 10)]
    
    idx = randint(0, 2)
    defense_bonus = 20 if category == 'barbare' and idx == 2 else 0
    return Weapon(names[idx], randint(stats[idx][0]-5, stats[idx][0]+5), stats[idx][1], defense_bonus)

def generate_random_armor():
    materials = ['béton', 'ronce', 'fer', 'pierre', 'sang', 'diamant']
    name = f'Armure de {choice(materials)}'
    return Armor(name, randint(20, 40), randint(15, 25))

def get_wizard_spells():
    library = [
        Spell('Lumière Divine', randint(15, 20), 20),
        Spell('Boule de Feu', randint(20, 25), 25),
        Spell('Éclair', randint(25, 30), 30),
        Spell('Vent Tranchant', randint(10, 15), 10),
        Spell('Pic de Glace', randint(15, 20), 15)
    ]
    return sample(library, 2)

# divine_light = Spell(f'Lumière Divine', randint(15, 20), 20)
# cerberus = Spell(f'Invocation de Cerbère', randint(20, 25), 25)
# nuclear_bomb = Spell(f'I am atomic', randint(25, 30), 30)
# flashing_light = Spell(f'Eblouissement', randint(10, 15), 10)
# fire_ball = Spell(f'Invocation Fire Ball',randint(15, 20), 15)
# ice_arrows = Spell(f'Flèches de givre', randint(20, 25), 20)
# fairy_light = Spell(f'lumière féerique', randint(1, 5), 5)
# evil_cat = Spell(f'Invocation méchant Nyan Cat', randint(5, 10), 10)
# wind_blades = Spell(f'Lames de vent', randint(10, 15), 15)
# black_hole = Spell(f'Trou Noir', randint(100, 185), 100)

# all_spells = [
#     'divine_light',
#     'cerberus',
#     'nuclear_bomb',
#     'flashing_light',
#     'fire_ball',
#     'ice_arrows',
#     'fairy_light',
#     'evil_cat',
#     'wind_blades',
#     'black_hole'
# ]    

# def spells_choice_generation (all_spells):
#     pass

def create_player(interface):
    """Utilise l'interface pour créer le joueur."""
    infos = interface.character_menu_display() 
    name = infos[0]
    c_class = infos[2] 
    
    armor = generate_random_armor()
    
    if c_class in ['1', 'hero', 'héro']:
        weapon = generate_random_weapon('hero')
        return Character(name, 100, weapon, armor, randint(10, 20))
        
    elif c_class in ['2', 'barbare']:
        weapon = generate_random_weapon('barbare')
        return Barbarian(name, 120, weapon, armor, randint(5, 15)) 
        
    elif c_class in ['3', 'mage']:
        weapon = generate_random_weapon('mage')
        spells = get_wizard_spells()
        return Wizard(name, 80, weapon, armor, randint(10, 25), 100, spells)

def create_opponent():
    """Crée un adversaire basique pour le 1v1."""
    weapon = generate_random_weapon('hero')
    armor = generate_random_armor()
    return Character("Le Vilain", 100, weapon, armor, randint(10, 20))

if __name__ == "__main__":
    game_ui = Interface()
    
    # 1. Intro
    game_ui.starting_game_display()
    
    # 2. Menu Principal
    # Note : Initial_menu renvoie un choix, on ne met pas la logique DANS le menu, mais le menu nous dit quoi faire.
    # Pour simplifier ici, on suppose que l'utilisateur veut faire du JCJ (choix 1) comme demandé.
    
    print(fg(255, 255, 255)) # Reset couleur
    
    # 3. Création du personnage joueur
    player = create_player(game_ui)
    print(f"\nPersonnage créé : {player.name} (HP: {player.hp}) avec {player.weapon.name} !")
    
    # 4. Création de l'adversaire (PVP simulé ou PNJ)
    # Le cahier des charges dit "instancier deux personnages" [cite: 55]
    opponent = create_opponent()
    print(f"Votre adversaire sera : {opponent.name} (HP: {opponent.hp}) !\n")
    
    input("Appuyez sur Entrée pour entrer dans l'arène...")
    
    # 5. Lancement de l'arène [cite: 90, 97]
    arena = Arena(player, opponent)
    arena.fight()



# # -> start of the game 
# game = Interface() # Generate the game 

# game.starting_game_display() # Display the start of the game

# first_character = game.character_menu_display() # return list[str]    #Initalizing character

# # Weapon choice
# if first_character[2] in ['hero', 'héro', '1'] :
#     first_character_weapon = hero_weapon_choice()
# elif first_character[2] in ['barbare', '2'] :
#     first_character_weapon = barbarian_weapon_choice()
# elif first_character[2] == ['mage', '3'] :
#     first_character_weapon = wizard_weapon_choice()
    
# # Armor choice
# if first_character[2] in ['hero', 'héro', '1'] :
#     first_character_armor = armor_choice()
# elif first_character[2] in ['barbare', '2'] :
#     first_character_armor = armor_choice()
# elif first_character[2] == ['mage', '3'] :
#     first_character_armor = armor_choice()


# # creation character
# if first_character[2]  in ['hero', 'héro'] :
#     player_1 = Character(first_character[0], 100, first_character_weapon, first_character_armor, )
# elif first_character[2]  == 'barbare' :
#     player_1 = Barbarian(first_character[0], 100, first_character_weapon, first_character_armor, )
# elif first_character[2]  == 'mage' :
#     player_1 = Wizard(first_character[0], 100, first_character_weapon, first_character_armor, 10, 100, all_spells)



# # # Generate some enemies
# # Enemy1 = Enemy("Marqués du sceau", 5, 10)                             ennemy_1 = Character("Marqués du sceau", 100, )
# # Enemy2 = Enemy("Frappe-fidèle", 5, 10)                                   ennemy_2 = Character("Frappe-fidèle", 100, )
# # Enemy3 = Enemy("Initié du gear", 5, 10)                                   ennemy_3 = Character("Initié du gear", 150, )
# # Enemy4 = Enemy("Sentinelle voilés", 10, 20)                             ennemy_4 = Character("Sentinelle voilés", 150, )
# # Enemy5 = Enemy("Juge des échos", 10, 20)                              ennemy_5 = Character("Juge des échos", 200, )
# # Enemy6 = Enemy("Enchainé sombre", 10, 20)                            ennemy_6 = Character("Enchainé sombre", 200, )
# # Boss = Enemy("Chef et Gardien du gear Ombre", 20, 30)         boss = Character("Chef et Gardien du gear Ombre", 500, )

#turn color to white,
print(fg(255, 255, 255), f'')
