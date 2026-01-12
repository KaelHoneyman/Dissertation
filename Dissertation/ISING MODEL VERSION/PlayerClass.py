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
        self.currentScore = initScore
        setattr(self, 'playerActFun', inputActFun)
        self.loc = location
        self.actHist = []
        self.tag = tag
        self.gamesPlayed = 0

    def __str__(self):
        return f'Player with score of {self.currentScore};\nPrevious roundset history of {self.actHist}; \nAction Function: {self.playerActFun.__name__};\nLocation: {self.loc}; \nand Tag: {self.tag}\n'

    def __repr__(self):
        return f'SCORE: {self.currentScore}; \nACTHIST: {self.actHist}; \nACTFUN: {self.playerActFun.__name__}; \nLOC: {self.loc}; \nTAG: {self.tag}'

    def ovrwrtActFun(self, inputActFun):
        setattr(self, 'playerActFun', inputActFun)

    def normaliseScore(self):
        if self.gamesPlayed == 0:
            self.gamesPlayed = 1
        self.currentScore = self.currentScore / self.gamesPlayed
        self.gamesPlayed = 0

    def getActFun(self):
        return self.playerActFun

    def addScore(self, n):
        self.currentScore += n

    def updateHist(self, n):
        self.actHist.append(n)

    def clearHist(self):
        self.actHist = []

    def clearScore(self):
        self.currentScore = 0

    def addGame(self):
        self.gamesPlayed += 1