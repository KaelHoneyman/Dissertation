from MetricSpaces.MetricSpaceClass import MetricSpace
import numpy as np

'''
    The Unweighted Network (aka graph) space has all points specified to be vertices on
    the graph. Each graph has its distance between another node to be the minimal
    distance between them.
'''

class UnweightedNetwork(MetricSpace):
    # To initialise, unlike r2 we need a concrete set of
    # of points and edges. We format this into a dictionary of
    # points and their neighbours
    def __init__(self, vertices, edges):
        self.vertices = vertices
        self.edges = edges
        self.neighbours = {vertex : [] for vertex in vertices}
        for index, edge in enumerate(edges):
            pointA = edge[0]
            pointB = edge[1]
            if pointA == pointB:
                raise ValueError(f'Edge {edge} with index {index} has same source and terminal vertex.')
            self.neighbours[pointA].append(pointB)
            self.neighbours[pointB].append(pointA)


    def verifyLocation(self, vertex):
        return vertex in self.neighbours
    
    def verifyEdge(self, edge):
        return (edge[0] in self.neighbours[edge[1]]) and (edge[1] in self.neighbours[edge[0]])
    
    def calculateD(self, pointA, pointB):
        #first check the points aren't totally isolated
        if self.neighbours[pointA] == [] or self.neighbours[pointB] == []:
            return np.inf        

        #do a breadth first search
        #initialise a queue
        queue = [pointA]
        visited = []
        #set up a distance dictionary initialised at inf for all other than A = 0
        vertList = self.vertices.copy()
        distList = [np.inf] * len(self.vertices)
        distances = zip(vertList, distList)
        distances = dict(distances)
        for entry in distances:
            entry = np.inf
        distances[pointA] = 0

        #whilst we can still check the queue for a new path
        while queue != []:
            #pick a new node from the queue
            currentNode = queue.pop(0)
            #check all of its neighbours and if the current node's d + 1 can beat theirs
            #rewrite over the top as we've found a faster way to get there
            for neighbour in self.neighbours[currentNode]:
                if neighbour not in visited:
                    queue.append(neighbour)
                    distances[neighbour] = distances[currentNode] + 1
                    visited.append(neighbour)
        #return whatever we found the fastest route to be
        return distances[pointB]
    def isEquivalent(self, pointA, pointB):
        return pointA == pointB
    
    def __str__(self):
        return "Unweighted Network\nVertices: {self.vertices};\nEdges:{self.edges}"
    def __repr__(self):
        return "VERTICES: {self.vertices};\nEDGES: {self.edges}"
