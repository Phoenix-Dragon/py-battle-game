from time import sleep as pause
from sty import fg

class Character_menu :
    def __init__(self):
        pass
    
    def menu_display(self):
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
        
