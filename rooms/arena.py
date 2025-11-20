from time import sleep as pause
from random import randint

class Arena :
    
    def __init__(self, first_character:object, second_character:object):
        self.first_character = first_character
        self.second_character = second_character

    def fight(self):
        # Attack management
        while self.first_character.hp > 0 and self.second_character.hp > 0 :          #whiole everyone is alive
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
        elif self.second_character.is_alive == False :
            print(f' Bravo ! Vous avez survécu. ')