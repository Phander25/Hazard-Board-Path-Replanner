import numpy as np
import random as rng
from player import *

wall = 99999
fire = 99998#to differentiate fire from wall and keep the boards simple and quantitive 
mudPath = 5
normalPath = 1

class Board:
    def __init__(self, size, walls = 0, mudPaths = 0, fireSources = 0):
        self.gameBoard = np.ones((size,size))
        self.size = size
        self.fires = []

        #generating board
        rng.seed(1)
        for i in range(mudPaths):
            pos = self.randPos()
            self.gameBoard[pos[0],pos[1]] = mudPath
        for i in range(walls):
            pos = self.randPos()
            self.gameBoard[pos[0],pos[1]] = wall
        for i in range(fireSources):
            pos = self.randPos(1)
            self.gameBoard[pos[0],pos[1]] = fire
            self.fires.append(pos)
        

    def randPos(self, rangey = 0, rangex = 0):
        return (rng.randint(0+rangey,self.size-1),rng.randint(0+rangex,self.size-1))

    
    #make board take a time step
    def playBoard(self, player: Player):
        for i in range(len(self.fires)):
            old = self.fires[i]
            self.fires[i][0] += rng.randint(1,-1)
            self.fires[i][1] += rng.randint(1,-1)
            if (self.fires[i] == player.location):
                self.fires = old
            else:
                self.gameBoard[self.fires[i][0],self.fires[i][1]] = fire
                self.gameBoard[old[0],old[1]] = 1
