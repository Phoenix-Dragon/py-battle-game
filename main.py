from characters.character import Character
from characters.barbarian import Barbarian
from characters.wizard import Wizard
from enemies.enemy import Enemy
from gears.weapon import Weapon
from gears.armor import Armor
from rooms.arena import Arena
from random import randint
from time import sleep as pause
from sty import fg
from os import system  as clear

# Generate two armors
armor_1 = Armor('Déicide', 50)
armor_2 = Armor('Démonicide', 50)

# Generate two weapons
weapon_1 = Weapon('Faux', 10)
weapon_2 = Weapon('Vrai', 10)

# Generate two characters
player_1 = Wizard('John', 100, weapon_1, armor_1, 5, 80)
player_2 = Character('Jane', 100, weapon_2, armor_2, 6)

# Generate some enemies
Enemy1 = Enemy("Marqués du sceau", 5, 10)
Enemy2 = Enemy("Frappe-fidèle", 5, 10)
Enemy3 = Enemy("Initié du gear", 5, 10)
Enemy4 = Enemy("Sentinelle voilés", 10, 20)
Enemy5 = Enemy("Juge des échos", 10, 20)
Enemy6 = Enemy("Enchainé sombre", 10, 20)
Boss = Enemy("Chef et Gardien du gear Ombre", 20, 30)

# Attack management
player_1.attack(player_2)
input('------------- Next ->')
player_1.attack(player_2)
input('------------- Next ->')
player_1.attack(player_2)
input('------------- Next ->')
player_1.attack(player_2)
input('------------- Next ->')
player_1.attack(player_2)
input('------------- Next ->')
player_1.attack(player_2)
input('------------- Next ->')
player_1.attack(player_2)
input('------------- Next ->')
player_1.attack(player_2)
input('------------- Next ->')
player_1.attack(player_2)
input('------------- Next ->')
player_1.attack(player_2)