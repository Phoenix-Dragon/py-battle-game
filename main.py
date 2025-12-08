from random import randint, sample, choice
from sty import fg
from os import system as clear
from time import sleep as pause
from characters.character import Character
from characters.barbarian import Barbarian
from characters.wizard import Wizard
from gears.weapon import Weapon
from gears.armor import Armor
from gears.spell import Spell
from rooms.arena import Arena
from menus.user_interface import Interface
from story.story import Story

opponent_names = [
    "Le Sanguinaire",
    "Frappe-Fidèle",
    "Sentinelle Voilée",
    "L'Initiée de l'Ombre",
    "Marqué du Sceau",
    "Le Destructeur",
    "Dame Vengeance",
    "Tueur d'Ombres",
    "Le Fléau des Rois",
    "Chevalier Solitaire"
]

def generate_random_weapon(category):
    """Generates a random weapon based on the category."""
    elements = ['lumière', 'glace', 'feu', 'ténèbre', 'sang', 'foudre']
    element = choice(elements)
    if category == 'hero':
        names = [f'Épée de {element}', f'Lance de {element}', f'Dagues de {element}']
        stats = [(35, 40), (30, 30), (20, 10)] 
    elif category == 'barbare':
        names = [f'Marteau de {element}', f'Hache de {element}', f'Bouclier de {element}']
        stats = [(60, 60), (60, 60), (40, 70)] 
    elif category == 'mage':
        names = [f'Baton de {element}', f'Grimoire de {element}', f'Sceptre de {element}']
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

def create_player(interface):
    """Use the interface to create the player."""
    infos = interface.character_menu_display() 
    name = infos[0]
    c_class = infos[2] 
    armor = generate_random_armor()
    if c_class in ['1', 'hero', 'héro']:
        weapon = generate_random_weapon('hero')
        return Character(name, 100, weapon, armor, randint(10, 20), True)
    elif c_class in ['2', 'barbare']:
        weapon = generate_random_weapon('barbare')
        return Barbarian(name, 120, weapon, armor, randint(5, 15), True) 
    elif c_class in ['3', 'mage']:
        weapon = generate_random_weapon('mage')
        spells = get_wizard_spells()
        return Wizard(name, 80, weapon, armor, randint(10, 25), 100, spells,True)

def create_opponent():
    """Creates a basic opponent for 1v1."""
    name = choice(opponent_names)
    opponent_class_choice = choice(['hero', 'barbare', 'mage'])
    armor = generate_random_armor()
    if opponent_class_choice == 'hero':
        weapon = generate_random_weapon('hero')
        return Character(name, 100, weapon, armor, randint(10, 20), is_player=False)
    elif opponent_class_choice == 'barbare':
        weapon = generate_random_weapon('barbare')
        return Barbarian(name, 120, weapon, armor, randint(5, 15), is_player=False)
    elif opponent_class_choice == 'mage':
        weapon = generate_random_weapon('mage')
        spells = get_wizard_spells()
        return Wizard(name, 80, weapon, armor, randint(10, 25), 100, spells, is_player=False)

# # Generate some enemies
# Enemy1 = Enemy("Marqués du sceau", 5, 10)                             ennemy_1 = Character("Marqués du sceau", 100, )
# Enemy2 = Enemy("Frappe-fidèle", 5, 10)                                   ennemy_2 = Character("Frappe-fidèle", 100, )
# Enemy3 = Enemy("Initié du gear", 5, 10)                                   ennemy_3 = Character("Initié du gear", 150, )
# Enemy4 = Enemy("Sentinelle voilés", 10, 20)                             ennemy_4 = Character("Sentinelle voilés", 150, )
# Enemy5 = Enemy("Juge des échos", 10, 20)                              ennemy_5 = Character("Juge des échos", 200, )
# Enemy6 = Enemy("Enchainé sombre", 10, 20)                            ennemy_6 = Character("Enchainé sombre", 200, )
# Boss = Enemy("Chef et Gardien du gear Ombre", 20, 30)         boss = Character("Chef et Gardien du gear Ombre", 500, )

if __name__ == "__main__":
    game_ui = Interface()
    player = None
    running = True
    game_ui.starting_game_display()

    while running:
        menu_choice = game_ui.initial_menu_display()
        if menu_choice == "1": 
            clear('cls')
            player = create_player(game_ui)
            wants_to_fight = True
            while wants_to_fight and player.is_alive:
                opponent = create_opponent()
                print(f"\n>>> Un nouvel adversaire entre dans l'arène : {opponent.name} ! <<<")
                arena = Arena(player, opponent)
                arena.fight()
                if player.is_alive:
                    print(f"\nBravo {player.name}, vous avez remporté ce duel !")
                    print(f"Il vous reste {player.hp:.2f} PV.")
                    sub_choice = ""
                    while sub_choice not in ["1", "2"]:
                        print("\nQue voulez-vous faire ?")
                        print("1. Enchaîner un autre combat (Adversaire aléatoire)")
                        print("2. Quitter l'arène (Retour au menu principal)")
                        sub_choice = input(">>> ")
                    if sub_choice == "2":
                        wants_to_fight = False
                        print("Vous quittez l'arène victorieux sous les applaudissements !")
                    else:
                        print("Vous vous préparez pour le prochain combat...")
                        print(f'Vous recevez un sort de soin mineur.')
                        player.hp += randint(10, 20)   
                else:
                    print("\nVous avez succombé à vos blessures...")
                    print("Game Over pour cette session d'arène.")
                    wants_to_fight = False
            input("Appuyez sur [Entrée] pour revenir au menu principal...")
        
        elif menu_choice == "2": 
            story_mod = Story(player)
            story_menu_choice = game_ui.story_mode_menu_display()
            if story_menu_choice == "1":
                difficulty_choice = game_ui.difficulty_menu_display() 
                if 'player' not in locals() or player is None:
                    print("\nCréation de votre personnage pour l'histoire...")
                    player = create_player(game_ui)
                story_instance = Story(player) 
                print(f"\nPréparation du mode Histoire en difficulté {difficulty_choice}...")
                result = story_instance.start_chapter1() 
                if result == "fight":
                    print("\n>>> DÉBUT DU COMBAT SCÉNARISÉ <<<")
                    opponent = create_opponent() 
                    arena = Arena(player, opponent)
                    arena.fight()
                if player.is_alive:
                     print("Vous avez survécu à l'embuscade...")
                     # The rest of the story will follow later...
                else:
                     print("Votre aventure s'arrête ici.")
                input("Appuyez sur [Entrée] pour revenir au menu principal...")

        elif menu_choice == "3": 
            print("Au revoir !")
            running = False

print(fg(255, 255, 255), f'')
