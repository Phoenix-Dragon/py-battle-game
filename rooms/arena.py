class Arena :
    
    def __init__(self, first_character, second_character):
        self.first_character = first_character
        self.second_character = second_character

    def fight(self):
        # Attack management
        while self.first_character.hp > 0 and self.second_character.hp > 0 :
            if self.first_character.speed == self.second_character :
                