from MetricSpaces.MetricSpaceClass import MetricSpace
import numpy as np
'''
 For the RealSquared space (R^2) all points should be a 1D array of length 2.
 Distance is defined as the euclidean metric
'''
    
class RealSquared(MetricSpace):
    def verifyLocation(self, point):
        return isinstance(point, np.ndarray) and (len(point) == 2)
    
    def calculateD(self, pointA, pointB):
        return (np.linalg.norm(pointA - pointB))
    
    def isEquivalent(self, pointA, pointB):
        for i in range(2):
            if pointA[i] != pointB[i]:
                return False
        return True
    
    def __str__(self):
        return "R^2 Euclidean Norm"
    def __repr__(self):
        return "R^2 Euclidean Norm"
    
'''
Subspace of (R^2), B10(0,0) which is a closed ball of radius 10 about the point (0,0)
'''

class B10_0_0(RealSquared):
    def verifyLocation(self, point):
        return super().verifyLocation(point) and super().calculateD(point, np.array([0,0])) <= 10
    
    def __str__(self):
        return "B10(0,0) as a subspace of " + super().__str__()
    
    def __repr__(self):
        return "B10(0,0) as a subspace of " + super().__str__()

class IntNGrid(RealSquared):
    def __init__(self, n):
        self.gridSize = n    
    def verifyLocation(self, point):
        return super().verifyLocation(point) and np.issubdtype(point.dtype, np.integer) and all((point <= self.gridSize)&(point >= 0))