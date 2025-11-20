from time import sleep as pause
from random import randint

class Arena :
    
    def __init__(self, first_character:object, second_character:object):
        self.first_character = first_character
        self.second_character = second_character

    def fight(self):
        print(f' Vous êtes entré en combat !' )
        print(f' Vous affrontez : {self.second_character.name}')
        print(f' Faites attention ! ')
        pause(2)
        while self.first_character.is_alive == True and self.second_character.is_alive == True:          #while everyone is alive
            if self.first_character.speed == self.second_character.speed :             # identical speed
                if self.first_character.weight == self.second_character.weight:       # identical speed and weight
                    selection = randint(0, 1)
                    if selection == 0 :
                        self.first_character.attack(self.second_character)
                        pause(2)
                        self.second_character.attack(self.first_character)
                        pause(2)
                    else : 
                        self.second_character.attack(self.first_character)
                        pause(2)
                        self.first_character.attack(self.second_character)
                        pause(2)
                elif self.first_character.weight < self.second_character.weight :    # identical speed but second_character is heavier than ...
                    self.first_character.attack(self.second_character)
                    pause(2)
                    self.second_character.attack(self.first_character)
                    pause(2)
                else :                                                                                                 # identical speed but first_character is heavier than ...
                    self.second_character.attack(self.first_character)
                    pause(2)
                    self.first_character.attack(self.second_character)
                    pause(2)
            elif self.first_character.speed < self.second_character.speed :           #first_character is faster than ...
                self.first_character.attack(self.second_character)
                pause(2)
                self.second_character.attack(self.first_character)
                pause(2)
            else :                                                                                                      #second_character is faster than ...
                self.second_character.attack(self.first_character)
                pause(2)
                self.first_character.attack(self.second_character)
                pause(2)
        if self.first_character.is_alive == False :
            print(f' Vous êtes mort')
            print(f' Il restait {self.second_character.hp} à {self.second_character.name}')
        elif self.second_character.is_alive == False :
            print(f' Bravo ! Vous avez survécu. ')
            print(f' Il te reste {self.first_character.hp}')