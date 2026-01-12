import random as rand
import copy
import numpy as np
emptyPattern = [0 for i in range(625)]

'''The following is preset population patterns for the default GUI I/O the 25x Simualtion'''

stripes = copy.deepcopy(emptyPattern)
for i in range(625):
    if (i % 25) % 4  == 0:
        stripes[i] = 1
    if (i % 25) % 4  == 1:
        stripes[i] = 2
    if (i % 25) % 4  == 2:
        stripes[i] = 3
    if (i % 25) % 4  == 3:
        stripes[i] = 4


tripleCheckers = copy.deepcopy(emptyPattern)
for i in range(625):
    tripleCheckers[i] = (i % 3) + 1

quadrupleCheckers = copy.deepcopy(emptyPattern)
for i in range(625):
    quadrupleCheckers[i] = (i % 4) + 1

isolatedUnit = copy.deepcopy(emptyPattern)
for i in range(625):
    isolatedUnit[i] = 1
isolatedUnit[313] = 2

quadrants = copy.deepcopy(emptyPattern)
for i in range(625):
    if i % 25 < 13:
        if i < 325:
            quadrants[i] = 1
        else:
            quadrants[i] = 3
    else:
        if i < 325:
            quadrants[i] = 2
        else:
            quadrants[i] = 4

fullyInterfaced = copy.deepcopy(emptyPattern)
for i in range(625):
    if i < 425:
        if i % 25 < 13:
            fullyInterfaced[i] = 1
        else:
            fullyInterfaced[i] = 2
    else:
        fullyInterfaced[i] = 3
    if (i%25) >= 8 and (i%25) <= 17 and i >= (9*25) and i <= (20 * 25):
        if i % 25 < 17:
            fullyInterfaced[i] = 4
    

randomSpread = copy.deepcopy(emptyPattern)
for i in range(625):
    randomSpread[i] = rand.randint(1,4)

