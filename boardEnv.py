import numpy as np
import random as rng
from player import *

wall = 99999
fire = 99998#to differentiate fire from wall and keep the boards simple and quantitive 
mudPath = 5
normalPath = 1

class Board:
    def __init__(self, size, walls = 0, mudPaths = 0, fireSources = 0, seed = 1):
        self.gameBoard = np.ones((size,size))
        self.normalBoard = self.gameBoard
        self.size = size
        self.fires = []

        #generating board
        rng.seed(seed)
        for i in range(walls):
            pos = self.randPos()
            self.gameBoard[pos[0],pos[1]] = wall
        self.normalBoard = self.gameBoard.copy()
        for i in range(mudPaths):
            pos = self.randPos()
            self.gameBoard[pos[0],pos[1]] = mudPath
        for i in range(fireSources):
            pos = self.randPos(1)
            self.gameBoard[pos[0],pos[1]] = fire
            self.fires.append(list(pos))
        

    def randPos(self, rangey = 0, rangex = 0):
        return (rng.randint(0+rangey,self.size-1),rng.randint(0+rangex,self.size-1))

    
    #make board take a time step
    def playBoard(self, player: Player):
        for i in range(len(self.fires)):
            old = list(self.fires[i])
            nr = self.fires[i][0] + rng.randint(-1, 1)
            nc = self.fires[i][1] + rng.randint(-1, 1)


            if (0 <= nr < self.size) and (0 <= nc < self.size) and ((nr, nc) != tuple(player.location)):
                self.fires[i] = [nr,nc]
                self.gameBoard[nr,nc] = fire
                self.gameBoard[old[0],old[1]] = normalPath

