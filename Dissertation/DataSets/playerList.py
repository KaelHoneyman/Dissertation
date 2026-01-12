import numpy as np
import random as rand
from PlayerClass import Player 
'''
The following file compiles all player action functions and the list of
players used in running the program. Edit anything in this file as you see fit for running the program.
'''
# The following function returns the opposite of a given action,
# useful for opposing what the opponent or yourself have just done
def invAct(x):
    return (x+1)%2 

'''
List of player action functions and their names,
 a few things to keep in mind:
  - round is initialised at 0
  - these are the names that should be used in construction when
    initializing below
'''

def always0(self, oppActHist, round):
    return 0

def always1(self, oppActHist, round):
    return 1

def titForTat(self, oppActHist, round):
    if round == 0:
        return 0
    else:
        return oppActHist[round-1]
    
def aTFT(self, oppActHist, round):
    if round == 0:
        return 1
    else:
        return invAct(oppActHist[round-1])

def titForTwoTat(self, oppActHist, round):
    if round == 0:
        return 0
    if round == 1:
        return 0
    prevAct = oppActHist[round-1]
    if (prevAct == oppActHist[round-2]) and (prevAct != self.actHist[round-1]):
        return invAct(self.actHist[round-1])
    else:
        return self.actHist[round-1]

def randomActor(self, oppActHist, round):
    return rand.choice([0,1])

def grudger(self, oppActHist, round):
    if round == 0:
        return 0
    elif 1 in oppActHist[round-1]:
        return 1 
    else:
        return 0

def alternate0(self, oppActHist, round):
    if round % 2 == 0:
        return 0
    else:
        return 1

def alternate1(self, oppActHist, round) :
    if round % 2 == 0:
        return 1
    else:
        return 0      
    
switchAct = {
        None: 0,
        always0 : 1,
        always1 : 2,
        titForTat : 3,
        aTFT: 4,
        titForTwoTat: 5,
        alternate0: 6,
        alternate1: 7,
    }   
'''END OF ACTION FUNCTIONS'''

'''
    Format each player as Player(actFun, location, initialScore, tag) then put them in a list.
'''
twoFivePlayerList = [None for i in range(625)]
for i in range(25):
    for j in range(25):
        twoFivePlayerList[i*25 + j] = Player(None, np.array([i,j]), tag = (i,j))
        

    

'''
playerList = [Player(titForTwoTat, np.array([0.0,0.0]), tag="01"),
                Player(always1, np.array([1.0,0.0]), tag="02"),
                Player(always1, np.array([0.5,0.5]), tag="03"),
                Player(titForTat, np.array([0.5,0.0]), tag="04"),
                Player(titForTat, np.array([0.6,0.0]), tag="05"),
                Player(titForTat, np.array([0.5,0.9]), tag="06"),
                Player(titForTat, np.array([0.99,0.0]), tag="07"),
                ]
'''
graphPlayerList = [Player(always1, 'A', tag="01"),
                   Player(always0, 'B', tag="02"),
                   Player(always0, 'C', tag="03"),
                   Player(titForTat, 'D', tag="04"),
                   Player(titForTwoTat, 'E', tag="05"),
                   Player(titForTat, 'F', tag="06"),
                   Player(titForTwoTat, 'G', tag="07"),
                   Player(always1, 'H', tag="08"),]