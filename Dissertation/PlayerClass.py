'''
    The examples (which you can edit)
    are currently formatted for
    the r2 example normed space. To refactor this
    for your own set of agents 
    Players are formatted (in R2) as:
    Player(actionFunction(), np.array[x,y], initialScore, tag)
    Types for the above are: function name, np.array, int, string 
'''
import numpy as np
import random as rand

#Player Instance Class
#Players have a location, action function and a score count
class Player:
    currentScore = 0
    gamesPlayed = 0
    #Any action a player takes is based on their own action history,
    #the opponent's and the time of the game
    def playerActFun(self, oppActHist, time):
        return 0
    
    def __init__(self, inputActFun, location, tag, initScore = 0):
        #Sets initial score of player
        self.currentScore = initScore
        #Overwrites player's action function with the input function
        setattr(self, 'playerActFun', inputActFun)
        #Gives the player a location for being in the space
        self.loc = location
        #Sets an empty action history to start with
        self.actHist = []
        #Sets a tag so the player can be tracked/monitored
        self.tag = tag
        #Sets the player's games played to 0 which will be referred to for normalising score
        self.gamesPlayed = 0

    def __str__(self):
        return f'Player with score of {self.currentScore};\nPrevious roundset history of {self.actHist}; \nAction Function: {self.playerActFun.__name__};\nLocation: {self.loc}; \nand Tag: {self.tag}\n'

    def __repr__(self):
        return f'SCORE: {self.currentScore}; \nACTHIST: {self.actHist}; \nACTFUN: {self.playerActFun.__name__}; \nLOC: {self.loc}; \nTAG: {self.tag}'

    #Overwrites the action function of the player
    def ovrwrtActFun(self, inputActFun):
        setattr(self, 'playerActFun', inputActFun)

    #Normalises the player's score based on how many games they played.
    def normaliseScore(self):
        if self.gamesPlayed == 0:
            self.gamesPlayed = 1
        self.currentScore = self.currentScore / self.gamesPlayed
        self.gamesPlayed = 0

    #Getter for the player's action function
    def getActFun(self):
        return self.playerActFun

    #Adds score to the player
    def addScore(self, n):
        self.currentScore += n

    #Adds an action to the player's history
    def updateHist(self, n):
        self.actHist.append(n)

    #Clears the player's action history
    def clearHist(self):
        self.actHist = []

    #Clears the player's score
    def clearScore(self):
        self.currentScore = 0

    #Increases the amount of games the player has played
    def addGame(self):
        self.gamesPlayed += 1