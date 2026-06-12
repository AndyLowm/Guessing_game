import random
class Game:
    def __init__(self, name:str="player1")-> None:
        self.number = 0
        self.count = 0
        self.scores = []
        self.player = name
        self.game_data ={
            "name" : self.player,
            "games_played" : len(self.scores),
            "game_history" : self.scores
        }

    def gen_number(self)-> int:
        """ Generates a random number for the game """
        self.number = random.randint(1,1000)
        return self.number

    def validate_guess(self, guess:str)-> bool:
        """ Check guess is an integer """
        return guess.isdigit()and 1 <= int(guess)
        
    def update_counter(self)->int:
        """ Updates the game counter """
        self.count += 1
        return self.count
    
    def update_game_data(self)-> None:
        """ Update and reset game counter """
        self.count = 0
        self.game_data["name"] = self.player
        self.game_data["games_played"] = len(self.scores)
        self.game_data["game_history"] = self.scores
        return
    
    def check_guess(self, guess: int) -> str:
        """ Checks the guess for being correct, if not returns higher or lower """
        self.update_counter()
        if guess == self.number:
            self.scores.append(self.count)
            return 'Win'
        else:
            return 'Higher' if guess < self.number else 'Lower'


if __name__ == "__main__":
    g1 = Game()
