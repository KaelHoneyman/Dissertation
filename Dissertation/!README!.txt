DOCUMENTATION CONTENTS:
How to understand a stochastic 2x2 game simply
Parameter Definition
How to understand the 25xSimulation Input
Running the 25xSimulation Input


==How to understand a stochastic 2x2 game simply==

    Agents are playing a game together for resources in pairs with 2 strategies each.
    When paired with another agent, an agent will pick A or B as their action as determined by their strategy -  as will their opponent.
    Each action chosen will be the played action if Tau == 0.
    Otherwise, at probability of Tau, the action is swapped to the other one. This is calculated independently for each agent and each round. 
    The following payouts are given as a result of the game (from the perspective of Agent1 playing against Agent2):
        If A was played by Agent1:
            Receive Alpha if Agent2 played A
            Receive Beta if Agent2 played B
        If B was played by Agent1:
            Receive Gamma if Agent2 played A
            Receive Delta if Agent2 played B
    Both agents are then made aware of their opponents move and they each add it to an effective memory stack which they may peek at if their strategy dictates.
    Repeat from the start until the game has been played as many times as an arbitrary round count dictates.

Before describing how this simulation works spatially fully, it’s important to describe the parameters that go into the work.
 
==Parameter Definition==

    Miscommunication probability (Tau): The chance that in a round one will betray one’s intentions with their actions. 
    Round Count: The amount of times two agents play the game between one another
    Radius of Interaction: The maximum distance agents can have between one another to play.
    Competition Threshold: The proportion of the whole population that is needed to have beaten an agent for said agent to reconsider their strategy (parameter is not generally within a spatial game simulation, this is only for this simulation input)
    Mutation Chance: Chance an agent will change to another random agent’s strategy
    Score Heatmap: Will map the numerical final score of each unit to a display 
    Strategies Included:
        Always A: Action A is always chosen (Royal Blue)
        Always B: Action B is always chosen (Red)
    Tit-For-Tat: Starts by choosing A, then copies the opponent’s last move (Slate Blue)
    Tit-For-Two-Tats: Starts by choosing A repeatedly. If ever the latest two moves by the opponent were B then chooses B until A is chosen by the opponent again. (Light Blue)
    ATFT: Starts by choosing B, then opposes the opponent’s last move (Brick Red)
    Alternate A: Start by choosing A and then alternate each round (Lime)
    Alternate B: Start by choosing B and then alternate each round (Dark Green) 

==How to understand the 25xSimulation Input==

Each agent is a pixel on the 25x25 graphic. 
Agents have the following properties:
    A strategy indicated by their colour on the graphic.
    A total score resetting every time frame
Each time frame consists of each agent pairing with each and every other agent within their radius and playing the game in a set of rounds in each pairing, size dictated by the round count. Games have stochasticity described by Tau. 
In this simulation, if an agent is doing worse than a percentage of the population described by the competition threshold then they are forced to adopt the strategy of the most well performing player in their radius.
There is also a chance an agent will randomly adopt the strategy of another random player in the space determined by the mutation chance.
The time frame will then be mapped onto a graph and added to the collection in order.
25 time frames are executed before the simulation prints the result. If Score Heatmap is enabled the a heatmap with a gradient between purple indicating low score and yellow indicating a high score will be printed for each timeframe as well. This is adjusted to be normalised by the maximum possible score in the game and the minimum possible score in the game.


==Running the 25xSimulation Input==

To run the program, execute/run 25xSimulation_Input.py
The presented GUI should allow you to modify the presets of the simulation accordingly.
When all the parameters have been set, press "Run Simulation" and after a bit of time loading the program will present a graphical display of the results of the simulation running (this will take some time to load).

To get an experience of the breadth of the base program's functionality please also run the Ising Model version.
