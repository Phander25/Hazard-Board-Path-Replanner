from boardEnv import *
from player import *

def runGame(size = 20):
    board = Board(size, walls = 15, mudpaths = 15, fireSources=3)
    player = Player(size, vision=2)
    steps = 0
    while player.notTerminal and steps < 500:
        player.takeTurn(board.gameBoard)
        board.playBoard(player)
        steps += 1
    print(f"Finished in {steps} steps | Final location: {player.location} | Reward: {player.reward}")