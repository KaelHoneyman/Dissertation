import MetricSpaces.RealSquaredClass as RealSquaredClass
from MetricSpaces.RealCubedClass import RealCubed
from MetricSpaces.UnweightedNetworkClass import UnweightedNetwork

r2 = RealSquaredClass.RealSquared()
b10 = RealSquaredClass.B10_0_0()
twentyFiveGrid = RealSquaredClass.IntNGrid(25)
r3 = RealCubed()
unweightNet = UnweightedNetwork(['A','B','C','D','E','F','G','H'], 
                            [('A','B'),
                             ('A','E'),
                             ('B','E'),
                             ('C','F'),
                             ('D','E'),
                             ('E','F'),
                             ('H','F'),
                             ('H','G'),
                             ('H','A'),
                             ('G','D')
                            ])
