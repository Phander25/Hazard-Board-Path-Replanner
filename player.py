import numpy as np

class Player:
    def __init__(self, size, vision = 1, location = (0,0), goal = None, omniscient = False):
        self.map = np.ones((size,size))
        self.location = location
        self.goal = goal if goal is not None else (size - 1, size - 1)
        self.reward = 0
        self.size = size
        self.notTerminal = True
        self.path = []
        self.omni = omniscient
        
        if(vision == 1):
            self.vision = (1,3)
        else:
            self.vision = (2,5)

    #traces square centered on player
    def lookAround(self, board:np.ndarray):
        if self.omni:
            self.map = board.copy()
            return

        for i in range(self.vision[1]):
            x = self.location[0]-self.vision[0]+i
            if x >= 0 and x < self.size:
                for t in range(self.vision[1]):
                    y = self.location[1]-self.vision[0]+t
                    if y >= 0 and y < self.size:
                        self.map[x,y] = board[x,y]
        return

    def takeTurn(self, board: np.ndarray):
        #update map and check if the goal is reached
        self.lookAround(board)
        if self.location == self.goal:
            self.notTerminal = False
            return
        
        direction = self.nextStep()
        if direction:
            self.move(direction)
            self.reward -= self.map[self.location[0], self.location[1]]

        if self.location == self.goal:
            self.notTerminal = False
        return

    def nextStep(self):
        if not self.path or self.map[self.path[0][0], self.path[0][1]] >= 99998:
            fullPath = self.constructPath()
            if not fullPath or len(fullPath) < 2:
                return None
            # fullPath[0] is current location
            self.path = fullPath[1:]

        nextPos = self.path.pop(0)
        dx = nextPos[0] - self.location[0]
        dy = nextPos[1] - self.location[1]

        if dx == -1: return "up"
        if dx == 1:  return "down"
        if dy == 1:  return "right"
        if dy == -1: return "left"
        return None
    
    # run A* if we don't have a path or if an obstacle is blocking the way (last condition is checked in nextStep before calling this function)
    def constructPath(self):
        def expFun(node):
            curr_x, curr_y = node[-1]
            neighbors = []
            # up, down, left, and right
            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nx, ny = curr_x + dx, curr_y + dy
                if 0 <= nx < self.size and 0 <= ny < self.size:
                    # Treat walls (99999) and fire (99998) as impassable
                    if self.map[nx, ny] < 99998:
                        neighbors.append(node + [(nx, ny)])
            return neighbors

        def isGoal(node):
            return node[-1] == self.goal

        def gValue(node):
            #adds all costs along path
            return sum(self.map[x, y] for x, y in node[1:])

        def hValue(node):
            #manhattan distance heuristic
            curr_x, curr_y = node[-1]
            return abs(curr_x - self.goal[0]) + abs(curr_y - self.goal[1])

        return self.a_star_search(self.location, expFun, isGoal, gValue, hValue)

    def a_star_search(self, startState, expFun, isGoal, gValue, hValue):
        startNode = [startState]
        frontier = {
            (startState,): {'node': startNode,'val': gValue(startNode),'hval': hValue(startNode)}
        }
        explored = {}

        while len(frontier) > 0:
            minKey = min(frontier.keys(), key=lambda k: frontier[k]['val'] + frontier[k]['hval'])

            data = frontier.pop(minKey)
            explored[minKey] = data
            node = data['node']

            if isGoal(node):
                return node

            for eNode in expFun(node):
                newKey = eNode[-1]
                newVal = gValue(eNode)
                newData = {'node': eNode, 'val': newVal, 'hval': hValue(eNode)}

                if newKey in frontier:
                    if newVal < frontier[newKey]['val']:
                        frontier[newKey] = newData
                elif newKey in explored:
                    if newVal < explored[newKey]['val']:
                        del explored[newKey]
                        frontier[newKey] = newData
                else:
                    frontier[newKey] = newData

        return None


    #take a move action
    def move(self, direction):
        match direction:
            case "up":
                if self.location[0]-1 >= 0:
                    self.location = (self.location[0] - 1, self.location[1])
            case "down":
                if self.location[0]+1 < self.size:
                    self.location = (self.location[0] + 1, self.location[1])
            case "right":
                if self.location[1]+1 < self.size:
                    self.location = (self.location[0], self.location[1]+ 1)
            case "left":
                if self.location[1]-1 >= 0:
                    self.location = (self.location[0], self.location[1]- 1)