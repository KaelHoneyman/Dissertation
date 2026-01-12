from MetricSpaces.MetricSpaceClass import MetricSpace
import numpy as np

'''
 For the RealCubed space (R^3) all points should be a 1D array of length 3.
 Distance is defined as the euclidean metric
'''
    
class RealCubed(MetricSpace):
    def verifyLocation(self, point):
        return isinstance(point, np.ndarray) and (len(point) == 3)
    
    def calculateD(self, pointA, pointB):
        return (np.linalg.norm(pointA - pointB))
    
    def isEquivalent(self, pointA, pointB):
        for i in range(3):
            if pointA[i] != pointB[i]:
                return False
        return True
    
    def __str__(self):
        return "R^3 Euclidean Norm"
    
    def __repr__(self):
        return "R^3 Euclidean Norm"
    
r3 = RealCubed()