import numpy as np

#generate nxn board with generation specifications
def generateBoard(size, walls = 0, mudPaths = 0, fireSources = 0, floodSources = 0):
    board = np.ones((size,size))

    return board

#make board take a time step (eg. fire is added to neighbour tiles and removed from current tile, )
def playBoard(board, timeSteps = 1):
    return board