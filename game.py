from boardEnv import *
from player import *

def runGame(size = 20):
    board = Board(size)
    player = Player(size)
    while player.notTerminal:
        player.takeTurn()
        board.playBoard()