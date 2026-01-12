import numpy as np
import copy 
import random as rand
from PlayerClass import Player
from DataSets.playerList import always0, always1

#Symmetric Game Instance Class
class SymGameInst:

    '''
    This function takes the given metric space, game, stochasticity and
    player objects and forms it into the actual game space.
    '''

    def __init__(self, game, tau, metSpace, playerList, radius, roundCount, mutatChance, maxTime):
        # The 2x2 symmetric game.
        self.game = game
        # The list of players in the game space.
        self.playerList = playerList
        # The Metric Space in which the players act. (X,d)
        # This determines the distance of players which makes the radius below make sense 
        self.metSpace = metSpace
        # The radius at which players will interact. Float.
        self.radius = radius
        # Tau is the probability the agent's actions go against their function. Float.
        self.tau = tau
        # Initial round is *always* set to 0. Should remain as a +ve int
        self.round = 0
        # How many rounds the players act upon before switching opponent.
        # Higher values make co-operative strategies more effective. +ve int
        self.roundCount = roundCount
        # How many time periods the simulator wants to run. 
        # Higher values do not change the dynamic of the game but will show
        # stable features of a game instance if said features do not change after
        # given time periods. +ve int
        self.maxTime = maxTime
        # This float for the default evolution method deterimes how many opponents
        # have to outcompete the agent for it to be forced to evolve what strategy
        # it has.
        self.compThresh = 0.65
        # This float determines how likely it is that an agent will randomly mutate into
        # another agent in a random location in the space.
        self.mutatChance = mutatChance

        # Upon initialisation verify that all players are in fact actually in usable locations
        for index, player in enumerate(self.playerList):
            if not self.metSpace.verifyLocation(player.loc):
                raise ValueError(f'{player}is in a non-existent location. Location is not valid for {self.metSpace}')
        #Also check players are all in unique locations
            for playerIndex in range(index+1, len(self.playerList)):
                player1 = self.playerList[playerIndex]
                if self.metSpace.isEquivalent(player.loc, player1.loc):
                    raise ValueError(f'{player}is at the same location as\n{player1}')

    def __str__(self):
        return f'Payoff Matrix: {self.game} \n Tau: {self.tau} \n Metric Space: {self.metSpace} \n List of players: {self.playerList} \n Radius: {self.radius} \n Round Count: {self.roundCount} \n maxTime: {self.maxTime}'


    '''
        Given two players with action functions, calculate the result of
        them playing those actions against one another, and update their action histories
    '''
    def calculatePayoff(self, pairing):
        # Setting the actions to be out of bounds such that if returns an error this means the
        # action functions are returning bogus.
        actions = [2,2]
        # Take the action functions of players
        actions[0] = pairing[0].playerActFun(pairing[0], pairing[1].actHist, self.round)
        actions[1] = pairing[1].playerActFun(pairing[1], pairing[0].actHist, self.round)
        # Calculate random numbers in [0,1] compare them to tau, if they're less than it flip
        # the player's action in that slot.
        missList = [rand.uniform(0, 1), rand.uniform(0, 1)]
        for index, num in enumerate(missList):
            if self.tau > missList[index]:
                actions[index] = (actions[index] + 1) % 2
        # Log the players' actions for this round        
        pairing[0].updateHist(actions[0])
        pairing[1].updateHist(actions[1])
        # Give back the payoffs as by the chosen game's payoff matrix
        return [self.game[actions[0]][actions[1]], self.game[actions[1]][actions[0]]]

    
    '''
        This is the default evolution method which may be adapted and changed if necessary. 
        Currently if a player has socre less than 65% of the population it is forced to
        adapt and take the strategy of its best performing neighbour.
        The evolveUnits simply evaluates whether the cull condition is true for a player and
        if so executes the evolution function on the player. Mutation occurs at a constant 
        probability.
    '''
    def evolveUnits(self):
        oldPlayerList =  copy.deepcopy(self.playerList)
        for player in self.playerList:
            if self.cullCondition(player):
                self.evolvePlayer(player, oldPlayerList)

    
    #Culling condition, by default this is if the player is worse than 65% of the entire population
    #Which assumes zero-sum resource sharing.
    def cullCondition(self, player):
        return True
        
    #Ising simulation o    
    def evolvePlayer(self, player, oldList):
        #(ISING) Create a copy of the player, simulate whether it would have been better 
        # to be the opposite spin, if so, switch to it.
        copyPlayer = copy.deepcopy(player)
        copyPlayer.currentScore = 0
        oldFun = player.getActFun()
        if oldFun == always1:
            newFun = always0
        if oldFun == always0:
            newFun = always1
        copyPlayer.ovrwrtActFun(newFun)
        pairs = []
        for p2 in oldList:
            distance = self.metSpace.calculateD(copyPlayer.loc,p2.loc)
            if distance <= self.radius and distance !=0:
                cP2 = copy.deepcopy(p2)
                pairs.append((copyPlayer,cP2))          
        for pairing in pairs:
            # Firstly clear the round counter and player move histories
            # Such that the round plays anew
            self.round = 0
            for i in range(self.roundCount):
                for playr in pairing:
                    playr.clearHist()
                # Iterator for the amount of rounds we specified:    
                roundResult = self.calculatePayoff(pairing)
                pairing[0].addScore(roundResult[0])
                pairing[1].addScore(roundResult[1])
        if copyPlayer.currentScore >= player.currentScore:
            player.ovrwrtActFun(newFun)
        
        




    '''
    In a game round all players connected by 
    a certain metric radius will interact with one another
    '''

    def playGameTime(self):
        pairs = []
        for player in self.playerList:
            player.clearScore()
        # Would be easier to use a typematch to set up the sets but then it's difficult
        # to remove duplicate pairs so a simple triangle equivalence search works.
        # The bit of code below just creates a list of players whilst ensuring no duplicates exist
        for i in range(len(self.playerList)):
            p1 = self.playerList[i]
            for j in range(i+1, len(self.playerList)):
                p2 = self.playerList[j]
                if self.metSpace.calculateD(p1.loc,p2.loc)<= self.radius:
                    pairs.append((p1,p2))
        #The game rounds are processed pairwise in the iterator below            
        for pairing in pairs:
            # Firstly clear the round counter and player move histories
            # Such that the round plays anew
            for player in pairing:
                player.clearHist()
            # Iterator for the amount of rounds we specified:    
            for i in range(self.roundCount):
                # Use the calculate payoff function to get the results of 
                # the player's actions and add them onto player scores
                roundResult = self.calculatePayoff(pairing)
                pairing[0].addScore(roundResult[0])
                pairing[1].addScore(roundResult[1])
            pairing[0].addGame()        
            pairing[1].addGame()

        
    
    # Defining the iteration of playing the sets of rounds
    # between pairs and then evolving the units as a consequence of their
    # score
    def playMaxTimePeriod(self):
        for i in range (self.maxTime):
            self.playGameTime()
            self.evolveUnits()



from DataSets.gameList import gameList

#=========================================Testing below here ====================================
#In our testing cases R^2 is used but others are packaged in the documents


#from DataSets.spaceList import twentyFiveGrid
#from DataSets.spaceList import b10

#from DataSets.playerList import twoFivePlayerList



#(game, tau, metSpace, playerList, radius, roundCount, mutatChance, maxTime):
#game = SymGameInst(gameList["hD"], 0.0, twentyFiveGrid, twoFivePlayerList, 1, 15, 5)



#game.playMaxTimePeriod()

# TESTING THE GRAPH SPACE



'''
game = SymGameInst(gameList["pDV"], 0.00, unweightNet, graphPlayerList, 1, 15, 0.0001, 5)
for i in range (game.maxTime):
            game.playGameTime()
            game.evolveUnits()
            for player in game.playerList:
                print(player)
            print("============NEW GAME TIME===============")
            '''

