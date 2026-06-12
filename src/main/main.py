from src.interface.interface import Interface
from src.game.game import Game

game = Game()
app = Interface(game)
app.start()