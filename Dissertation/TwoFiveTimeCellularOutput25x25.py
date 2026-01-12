import matplotlib.pyplot as plt
import matplotlib.colors as colours
import numpy as np
import random as rand

import SymGameInstClass as SGame
import DataSets.playerList as playFuns

from DataSets.playerList import twoFivePlayerList
from DataSets.spaceList import twentyFiveGrid
import DataSets.gameList as SGames

''' 
    The following is a wrapper of the SymGameInst class that gives a graphical output based on how it runs.
    Executing runSimulation given the inputs of how the program is to function will print the 2D 25x25 
    lattice based output version of the simulation over 25 time frames.
'''


def runSimulation(layout, gameInp, tauInp, roundCount, radiusInp, strategyList, scoreHeat, compThresh, mutChance):

    #Initialise the array for the interpreter of the colour values.
    strategyArray = np.zeros((25,25))
    scoreArray = np.zeros((25,25,25))

    #Initialisiation of the Game instatnce
    game = SGame.SymGameInst(gameInp, tauInp, twentyFiveGrid, twoFivePlayerList, radiusInp, roundCount, mutChance, maxTime=25)
    game.compThresh = compThresh


    for i in range(625):
        n = layout[i]
        if n == 1:
            game.playerList[i].ovrwrtActFun(strategyList[0])
        if n == 2:
            game.playerList[i].ovrwrtActFun(strategyList[1])
        if n == 3:   
            game.playerList[i].ovrwrtActFun(strategyList[2])
        if n == 4: 
            game.playerList[i].ovrwrtActFun(strategyList[3])

    fig = plt.figure()

    for i in range(game.maxTime):
        # First print the graph
        # In this graph we use the boundary norm to stick the strategies into buckets
        # This makes it easier to display discrete items (i.e the strategies in this case)
        # Since we're graphing for the case of 25x25 this means a loss of generality occurs 
        # wrt metric spaces
    
        for j in range(25):
            for k in range(25):
                tagFun = game.playerList[(j*25)+k].getActFun()
                strategyArray[j][k] = playFuns.switchAct[tagFun]

        colourMap = colours.ListedColormap(['white', 'blue', 'red', 'darkslateblue', 'firebrick', 'deepskyblue', 'olivedrab', 'palegreen'])
        colourClasses = [0,1,2,3,4,5,6,7,8]
        norm = colours.BoundaryNorm(colourClasses, colourMap.N)

        ax = fig.add_subplot(5, 5, i+1)
        ax.imshow(strategyArray, cmap=colourMap, norm=norm)
        plt.tick_params(top=False, bottom=False, right=False, left=False, labelleft=False, labelbottom=False) 


        

        game.playGameTime()
        game.evolveUnits()

        for j in range(25):
            for k in range(25):
                scoreArray[i][j][k] = game.playerList[(j*25)+k].currentScore
        #print(strategyArray)

    if scoreHeat == False:
        plt.show()

    if scoreHeat == True:
        fig2 = plt.figure()
        gameList = []
        scoreList = np.zeros((25, 625))
        meanVal = np.zeros((25))
        rangeVal = np.zeros((25))
        for tup in gameInp:
            for val in tup:
                gameList.append(val)
        for i in range(25):
            for j in range(25):
                for k in range(25):
                    scoreList[i][j*25+k] = scoreArray[i][j][k]
            rangeVal[i] = max(scoreList[i]) - min(scoreList[i])
            rangeVal[i] = np.floor(rangeVal[i] * 1000) / 1000
            meanVal[i] = sum(scoreList[i]) / len(scoreList[i])
            meanVal[i] = np.floor(meanVal[i] * 1000) / 1000


        

        vMax = roundCount*max(gameList)
        vMin = roundCount*min(gameList)

        for i in range(25):
            norm = colours.Normalize(vmin=vMin, vmax=vMax)
            ax = fig2.add_subplot(5,5,i+1)
            ax.imshow(scoreArray[i],cmap='plasma', norm=norm)
            ax.set_title(f"Mean ={meanVal[i]}, Range = {rangeVal[i]}", fontsize=10)
            plt.tick_params(top=False, bottom=False, right=False, left=False, labelleft=False, labelbottom=False)
        
        plt.show()