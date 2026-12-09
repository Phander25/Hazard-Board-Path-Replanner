import numpy as np

class Player:
    def __init__(self, size, vision = 1, location = (0,0), goal = None):
        self.map = np.ones((size,size))
        self.location = location
        self.goal = goal if goal is not None else (size - 1, size - 1)
        self.reward = 0
        self.size = size
        self.notTerminal = True
        self.path = []
        #this is to avoid slow down and provides the 2 settings for vision 1 step around or 2 with squares of 3x3 or 5x5 respectively
        if(vision == 1):
            self.vision = (1,3)
        else:
            self.vision = (2,5)

    #traces square centered on player
    def lookAround(self, board:np.ndarray):
        for i in range(self.vision[1]):
            x = self.location[0]-self.vision[0]+i
            if x >= 0 and x < self.size:
                for t in range(self.vision[1]):
                    y = self.location[1]-self.vision[0]+t
                    if y >= 0 and y < self.size:
                        self.map[x,y] = board[x,y]
        return True

    def takeTurn(self):
        self.move(self.nextStep())
        return

    def nextStep(self):
        return
    
    #A* based on the current knowledge
    def constructPath(self):
        return

    #take a move action
    def move(self, direction):
        match direction:
            case "up":
                if self.location[0]-1 >= 0:
                    self.location[0]-=1
            case "down":
                if self.location[0]+1 < self.size:
                    self.location[0]+=1
            case "right":
                if self.location[1]+1 < self.size:
                    self.location[1]+=1
            case "left":
                if self.location[1]-1 >= 0:
                    self.location[1]-=1