'''
List of base games for functional testing, 
base values are tuples of form ((alpha,beta),(gamma,delta)) 
and assignments are made based on what order these take. Each
game is indexed by their name in this dictionary.

These inequalities are not strict but it follows by the equivalence
classes established by Robinson and Goforth that any other game just
changes the inequality between elements of these matrices.
'''

gameList = {
    "pD"  : ((3,1),(4,2)), # Prisoner's Dilemma
    "sH"  : ((4,1),(3,2)), # Stag Hunt
    "bOS" : ((1,3),(4,2)), # Battle of Sexes
    "hD"  : ((3,2),(4,1)), # Chicken / Hawk Dove
    "nC"  : ((4,2),(3,1)), # No Conflict
    "cO"  : ((4,2),(1,3)), # Co-ordination

    "*pD"  : ((1,2),(4,3)), # Anti Prisoner's Dilemma
    "*sH"  : ((4,3),(1,2)), # Anti Stag Hunt
    "*bOS" : ((2,3),(4,1)), # Anti Battle of Sexes
    "*hD"  : ((2,1),(4,3)), # Anti Chicken / Hawk Dove
    "*nC"  : ((4,3),(2,1)), # Anti No Conflict
    "*cO"  : ((4,1),(2,3)), # Anti Co-ordination


    #=============Variants=====================
    "pDV" : ((2,-3),(3,0)),   # Prisoner's Dilemma Variant
    "hDV" : ((2,0),(3,-3)),   # Hawk Dove Variant
    "sHV"  : ((20,0),(10,5)),  # Stag Hunt Variant
    "*bOSV" : ((0,2),(3,-3)),  # Anti-BoS Variant
    }