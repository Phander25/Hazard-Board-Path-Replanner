from boardEnv import *
from player import *

def runGame(size = 20,seed = 1):
    board = Board(size, 15, 15, 3, seed)
    player = Player(size, 2)
    steps = 0
    while player.notTerminal and steps < 500:
        player.takeTurn(board.gameBoard)
        board.playBoard(player)
        steps += 1
    print(f"Finished in {steps} steps | Final location: {player.location} | Reward: {player.reward}")