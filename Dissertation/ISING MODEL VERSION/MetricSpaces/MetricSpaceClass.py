from abc import ABC, abstractmethod
import numpy as np
'''
**Metric Space Class**
It is assumed that any points are passed in the
context of an actual metric space. As such metric axioms are not tested here for points
All metric space subclasses must satisfy the condition of being able
to verify that a given point resides within the space and what the distance
between any two points are.
'''
class MetricSpace:
    @abstractmethod
    def verifyLocation(self, point):
        pass
    @abstractmethod
    def calculateD(self, pointA, pointB):
        pass
    @abstractmethod
    def isEquivalent(self, pointA, pointB):
        pass

    # Using the calculateDistance() method define
    # the sublist of a list of points that are within the radius
    # of another point distinct from the list.
    # Since in the simualtions there are finitely many points this is 
    # done by exhaustion 
    def giveCBall(self, x_0, xList, r):
        ball = []
        for x in xList:
            if self.calculateD(x_0.loc, x.loc) <= r:
                ball.append(x)
        return ball