import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import DataSets.patternList as popPatn
import DataSets.playerList as playFuns
from TwoFiveTimeCellularOutput25x25 import *
from ttkthemes import ThemedTk

'''The following is a '''

root = ThemedTk()
root.title("25xSimulation Input")
root.set_theme("clearlooks")
root.geometry("800x435")

root.resizable(False, False)

FOOTER_ROW = 8


#LAYOUT STYLE LABEL AND BOX
styleSelect = ["Stripes",
                "Triple Checkers",
                "Quadruple Checkers",
                "Isolated Unit",
                "Quadrants",
                "Fully Interfaced",
                "Random Spread"]
styleLabel = ttk.Label(root, text="LAYOUT STYLE:",)
styleLabel.grid(row = 0, column=0, columnspan=2)
labelDrop = ttk.Combobox(root, values = styleSelect, state = "readonly")
labelDrop.set("Random Spread")
labelDrop.grid(row = 0, column=2, columnspan=2)

#Corresponding the strings to the array patterns
patternMatcher = {"Stripes" : popPatn.stripes,
                  "Triple Checkers" : popPatn.tripleCheckers,
                  "Quadruple Checkers" : popPatn.quadrupleCheckers,
                  "Isolated Unit" : popPatn.isolatedUnit,
                  "Quadrants" : popPatn.quadrants,
                  "Fully Interfaced" : popPatn.fullyInterfaced,
                  "Random Spread" : popPatn.randomSpread,
    
}

#PARAMETERS TITLE LABEL
paramLabel = ttk.Label(root, text="PARAMETERS:")
paramLabel.grid(row = 0, column=4, columnspan=6)

#IMAGES FOR LAYOUTS
stripesImgFile = Image.open("Stripes.png")
stripesImg = stripesImgFile.resize((300,300), resample=Image.Resampling.LANCZOS)
stripesImgTk = ImageTk.PhotoImage(stripesImg)

tripCheckerImgFile = Image.open("TripCheckers.png")
tripCheckerImg = tripCheckerImgFile.resize((300,300), resample=Image.Resampling.LANCZOS)
tripCheckerImgTk = ImageTk.PhotoImage(tripCheckerImg)

quadCheckerImgFile = Image.open("QuadCheckers.png")
quadCheckerImg = quadCheckerImgFile.resize((300,300), resample=Image.Resampling.LANCZOS)
quadCheckerImgTk = ImageTk.PhotoImage(quadCheckerImg)

isolatedImgFile = Image.open("IsolatedUnit.png")
isolatedImg = isolatedImgFile.resize((300,300), resample=Image.Resampling.LANCZOS)
isolatedImgTk = ImageTk.PhotoImage(isolatedImg)

quadrantsImgFile = Image.open("Quadrants.png")
quadrantsImg = quadrantsImgFile.resize((300,300), resample=Image.Resampling.LANCZOS)
quadrantsImgTk = ImageTk.PhotoImage(quadrantsImg)

fullyInterfacedImgFile = Image.open("FullyInterfaced.png")
fullyInterfacedImg = fullyInterfacedImgFile.resize((300,300), resample=Image.Resampling.LANCZOS)
fullyInterfacedImgTk = ImageTk.PhotoImage(fullyInterfacedImg)

randomImgFile = Image.open("Random.png")
randomImg = randomImgFile.resize((300,300), resample=Image.Resampling.LANCZOS)
randomImgTk = ImageTk.PhotoImage(randomImg)

gridImage = tk.Label(root, image=randomImgTk)
gridImage.grid(row=1, column=0, columnspan=4, rowspan=7)

nameToImage = { 
    "Stripes" : stripesImgTk,
    "Triple Checkers" : tripCheckerImgTk,
    "Quadruple Checkers" : quadCheckerImgTk,
    "Isolated Unit" : isolatedImgTk,
    "Quadrants" : quadrantsImgTk,
    "Fully Interfaced" : fullyInterfacedImgTk,
    "Random Spread" : randomImgTk
    
}

def updateImage(event):
    imageNew = nameToImage[labelDrop.get()]
    gridImage.config(image=imageNew)
    gridImage.image = imageNew

labelDrop.bind("<<ComboboxSelected>>", updateImage)


#PARAMETERS LABELS
gamePreBoxLabel = ttk.Label(root, text="Game Presets:")
gamePreBoxLabel.grid(row = 1, column=4, columnspan=2)

gameCustBoxLabel = ttk.Label(root, text="Custom Game (Alpha, Beta, Gamma, Delta):", width =30, wraplength=190, justify="center")
gameCustBoxLabel.grid(row = 2, column=4, columnspan=2)

tauBoxLabel = ttk.Label(root, text="Miscommunication Probability (Tau):")
tauBoxLabel.grid(row = 3, column=4, columnspan=2)

roundCountBoxLabel = ttk.Label(root, text="Round Count:")
roundCountBoxLabel.grid(row = 4, column=4, columnspan=2)

radiusBoxLabel = ttk.Label(root, text="Radius of Interaction:")
radiusBoxLabel.grid(row = 5, column=4, columnspan=2)

compThresh = ttk.Label(root, text="Competition Threshold:")
compThresh.grid(row = 6, column=4, columnspan=2)

mutationLabel = ttk.Label(root, text="Mutation Chance:")
mutationLabel.grid(row = 7, column=4, columnspan=2)

#PARAMETERS DROPDOWN BOXES
gameSelect = [  "Prisoner's Dilemma",
                "Stag Hunt",
                "Battle of Sexes",
                "Chicken",
                "No Conflict",
                "Co-ordination",

                "Anti-BoS",
                "Anti-Co-ord",

                "PD (Variant)",
                "Hawk Dove",
                "SH (Variant)",
                "Anti-BoS (Variant)"]

gameDict = { "Prisoner's Dilemma"   : ((3,1),(4,2)),
                "Stag Hunt"         : ((4,1),(3,2)),
                "Battle of Sexes"   : ((1,3),(4,2)),
                "Chicken"           : ((3,2),(4,1)), 
                "No Conflict"       : ((4,2),(3,1)),
                "Co-ordination"     : ((4,2),(1,3)),

                "Anti-BoS"          : ((2,3),(4,1)),
                "Anti-Co-ord"       : ((4,1),(2,3)),

                "PD (Variant)"      : ((2,-3),(3,0)),
                "Hawk Dove"         : ((2,0),(3,-3)),
                "SH (Variant)"      : ((20,0),(10,5)),
                "Anti-BoS (Variant)" : ((0,2),(3,-3)),}

gameDrop = ttk.Combobox(root, values = gameSelect, state = "readonly")
gameDrop.set("GAME UNSELECTED")
gameDrop.grid(row = 1, column=6, columnspan=4)

#PARAMETERS INPUT BOXES
GREEK_SPIN_WIDTH = 5

alphaSpin = ttk.Spinbox(root, from_=-100, to=100, increment=1, width=GREEK_SPIN_WIDTH)
alphaSpin.set(0)
alphaSpin.grid(row=2, column=6)

betaSpin = ttk.Spinbox(root, from_=-100, to=100, increment=1, width=GREEK_SPIN_WIDTH)
betaSpin.set(0)
betaSpin.grid(row=2, column=7)

gammSpin = ttk.Spinbox(root, from_=-100, to=100, increment=1, width=GREEK_SPIN_WIDTH)
gammSpin.set(0)
gammSpin.grid(row=2, column=8)

deltSpin = ttk.Spinbox(root, from_=-100, to=100, increment=1, width=GREEK_SPIN_WIDTH)
deltSpin.set(0)
deltSpin.grid(row=2, column=9)

#Functions to overwrite the spinboxes
def takePreset(event):
    name = gameDrop.get()
    matrix = gameDict[name]
    alphaSpin.set(matrix[0][0])
    betaSpin.set(matrix[0][1])
    gammSpin.set(matrix[1][0])
    deltSpin.set(matrix[1][1])
    
gameDrop.bind("<<ComboboxSelected>>", takePreset)


tauSpin = ttk.Spinbox(root, from_=0, to=0.5, increment=0.01, width=6, state="readonly")
tauSpin.set(0.05)
tauSpin.grid(row=3, column=6, columnspan=4)

rCountSpin = ttk.Spinbox(root, from_=1, to=20, increment=1, width=6, state="readonly")
rCountSpin.set(15)
rCountSpin.grid(row=4, column=6, columnspan=4)

radiusSpin = ttk.Spinbox(root, from_=1, to=36, increment=0.5, width=6, state="readonly")
radiusSpin.set(1)
radiusSpin.grid(row=5, column=6, columnspan=4)

compSpin = ttk.Spinbox(root, from_=0, to=100, increment=0.01, width=6, state="readonly")
compSpin.set(0.65)
compSpin.grid(row=6, column=6, columnspan=4)

mutatSpin = ttk.Spinbox(root, from_=0, to=1, increment=0.0001, width=6, state="readonly")
mutatSpin.set(0.0001)
mutatSpin.grid(row=7, column=6, columnspan=4)

#RENDER COLOURED SQUARES FOR THE KEY
#RED
redFile = Image.open("Red.png")
redSized = redFile.resize((50,50))
redKey = ImageTk.PhotoImage(redSized)

redPhoto = tk.Label(root, image=redKey)
redPhoto.grid(row=FOOTER_ROW, column=1, rowspan=2)
#BLUE
blueFile = Image.open("Blue.png")
blueSized = blueFile.resize((50,50))
blueKey = ImageTk.PhotoImage(blueSized)

bluePhoto = tk.Label(root, image=blueKey)
bluePhoto.grid(row=FOOTER_ROW, column=3, rowspan=2)
#GREEN
greenFile = Image.open("Green.png")
greenSized = greenFile.resize((50,50))
greenKey = ImageTk.PhotoImage(greenSized)

greenPhoto = tk.Label(root, image=greenKey)
greenPhoto.grid(row=FOOTER_ROW, column=5, rowspan=2)
#YELLOW
yellowFile = Image.open("Yellow.png")
yellowSized = yellowFile.resize((50,50))
yellowKey = ImageTk.PhotoImage(yellowSized)

yellowPhoto = tk.Label(root, image=yellowKey)
yellowPhoto.grid(row=FOOTER_ROW, column=9, rowspan=2)

#COLOUR LABELS
redLabel = ttk.Label(root, text="Red:")
redLabel.grid(row = FOOTER_ROW, column=0)

blueLabel = ttk.Label(root, text="Blue:")
blueLabel.grid(row = FOOTER_ROW, column=2)

greenLabel = ttk.Label(root, text="Green:")
greenLabel.grid(row = FOOTER_ROW, column=4)

yellowLabel = ttk.Label(root, text="Yellow:")
yellowLabel.grid(row = FOOTER_ROW, column=6, columnspan=3)

#COLOUR DROPDOWN BOXES
strategyChoices = ["Always A",
        "Always B",
        "Tit-For-Tat",
        "Anti-Tit-For-Tat",
        "Tit-For-Two-Tats",
        "Alternate After A",
        "Alternate After B",]

#RED
redDrop = ttk.Combobox(root, values = strategyChoices, state = "readonly")
redDrop.set("Always A")
redDrop.grid(row = FOOTER_ROW+1, column=0)
#BLUE
blueDrop = ttk.Combobox(root, values = strategyChoices, state = "readonly")
blueDrop.set("Always A")
blueDrop.grid(row = FOOTER_ROW+1, column=2)
#GREEN
greenDrop = ttk.Combobox(root, values = strategyChoices, state = "readonly")
greenDrop.set("Always A")
greenDrop.grid(row = FOOTER_ROW+1, column=4)
#YELLOW
yellowDrop = ttk.Combobox(root, values = strategyChoices, state = "readonly")
yellowDrop.set("Always A")
yellowDrop.grid(row = FOOTER_ROW+1, column=6, columnspan=3)

#Dictionary matching strategies to functions
stratFuns = {"Always A" : playFuns.always0,
        "Always B" : playFuns.always1,
        "Tit-For-Tat" : playFuns.titForTat,
        "Anti-Tit-For-Tat" : playFuns.aTFT,
        "Tit-For-Two-Tats" : playFuns.titForTwoTat,
        "Alternate After A": playFuns.alternate0,
        "Alternate After B": playFuns.alternate1
    
}

scoreMapOn = tk.BooleanVar(value=False)

scoreHeatMap = ttk.Checkbutton(root, text="Score Heatmap", variable=scoreMapOn, onvalue=True, offvalue=False)
scoreHeatMap.grid(row = FOOTER_ROW+2, column=0, columnspan=10)


#RUN
#First, get the game input and format it as a 2x2 tuple
def runClick():
    gameTuple = ((float(alphaSpin.get()),
                  float(betaSpin.get())),
                  
                  (float(gammSpin.get()),
                   float(deltSpin.get())))
    pattern = patternMatcher[labelDrop.get()]
    stratList = [redDrop.get(),blueDrop.get(),greenDrop.get(),yellowDrop.get(),]
    playFunsList = [stratFuns[i] for i in stratList] 
    
    runSimulation(layout=pattern, gameInp=gameTuple, tauInp=float(tauSpin.get()), roundCount=int(rCountSpin.get()), radiusInp=float(radiusSpin.get()), strategyList=playFunsList, scoreHeat=scoreMapOn.get(), compThresh = float(compSpin.get()), mutChance = float(mutatSpin.get()))

#RUN BUTTON

runButton = ttk.Button(root, text="Run Simulation", command=runClick,  width = 20)
runButton.grid(row=FOOTER_ROW+3,column = 0, columnspan=9,)

root.mainloop()