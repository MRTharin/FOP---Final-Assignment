'''
maindemoSnow.py - Maindemo file of the thermal distribution in a Snow day

Student Name: Rovindu Tharin
Student ID  :22188221

Version History:
    - 11/9/24 - original version released
    - 15/9/24, 16/9/24, 17/9/24 - completed the task 4
    - 24/9/24 - tested the pond items
    - 29/9/24 - adjusted the code for 3d array rgb format
    - 30/9/24 - Added user inputs and Blocks adjusted accordingly
    - 1/10/24 - Changed variable names to Pascal Case
    - 2/10/24 - Did the thermal simulation for 24 hours
    - 4/10/24 - Fixed the changing tree pos, color and size
    - 6/10/24 - Successfully added day night rgb transistions
    - 7/10/24 - Successfully added average temp of one plot
    - 8/10/24 - Successfully added the thermal plot and calculation
    - 8/10/24 - Added user input and exception handling
    - 9/10/24 - Successfully added the thermal analysis report
    - 9/10/24 - Successfully added csv file reading and error handling for garden plants
'''
#Importing libraries and packages
import sys
import os
import random
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
from scipy.stats import norm
import time
from matplotlib.widgets import Button
from canopy import *

#Method for RGBImage Generation
def GenerateImageRGB(b, MShape):
    Grid = np.ones((MShape[0]*80, MShape[1]*100, 3))  # 80 x 100 3D Grid 
    
    for Block in b:
        (CxStart,RyStart) = Block.GetTopLeft() # x,y mapping to column,row
        Grid[RyStart:RyStart+80,CxStart:CxStart+100,:] = Block.GenerateImageRGB()[:,:,:]
    return Grid

#Method for Thermal Image Generation
def GenerateImageThermal(b, MShape):
    Grid = np.ones((MShape[0]*80, MShape[1]*100)) * 5  # 80 x 100 Grid with colour map of 7.5
    
    for Block in b:
        (CxStart,RyStart) = Block.GetTopLeft() # x,y mapping to column,row
        Grid[RyStart:RyStart+80,CxStart:CxStart+100] = Block.GenerateImageThermal()[:,:]
    return Grid
    
def SaveReport(event): #Method to save the thermal report in button
    plt.savefig("SnowThermalAnalysisReport.png")
    
def Exit(event): #Method of exit button
    sys.exit()
    
def GoToSunny(event): #Method of goto summer button
    print("\nSince you are going to sunny day, please enter the number of rows and coloumns you want in the grid!\n")
    NumRowsR = input("Enter number of rows in Grid: ")
    NumColsR = input("Enter number of columns in Grid: ")

    
    
    os.system('cd ..')
    os.system('cd SunnyScenario')
    print(os.getcwd())
    #os.system('cd SunnyScenario')
    #os.system(f'python3 maindemoSunny.py {NumRowsR} {NumColsR}')
    #sys.exit()

def main(): 
    print("##### WELCOME TO THE SNOW DAY SIMULATION #####")
        
    try: #Exception Handling
        #Taking commandline arguements for the number of rows and columns in the grid
        NumRows = int(sys.argv[1])
        NumCols = int(sys.argv[2])
        print(f"You have entered Number of rows as {NumRows} and columns as {NumCols}\n")
        while(NumRows<=0 or NumRows>20):                                    #while the value is not in between 1 and 20
            print("Out of range, please enter a number between 1 and 20 as row number!")  
            NumRows = int(input("Enter number of rows in Grid: "))          
     
        while(NumCols<=2 or NumCols>20):                                    #while the value is not in between 3 and 20
            print("Out of range, please enter a number between 3 and 20 as column number!")  
            NumCols = int(input("Enter number of columns in Grid: ")) 
    except IndexError: # If values are not entered in the command line
        print("It seems like you haven't read the README file, No worries, lets start with the parameters\n")
        NumRows = int(input("Enter number of rows in Grid: "))            
        while(NumRows<=0 or NumRows>20):                                    #while the value is not in between 1 and 20
            print("Out of range, please enter a number between 1 and 20 as row number!")  
            NumRows = int(input("Enter number of rows in Grid: "))          

        NumCols = int(input("Enter number of columns in Grid: "))           
        while(NumCols<=2 or NumCols>20):                                    #while the value is not in between 3 and 20
            print("Out of range, please enter a number between 3 and 20 as column number!")  
            NumCols = int(input("Enter number of columns in Grid: ")) 
    except ValueError:# If wrong input is given
        print("In the command line you should enter only numbers!\n")
        NumRows = int(input("Enter number of rows in Grid: "))            
        while(NumRows<=0 or NumRows>20):                                    #while the value is not in between 1 and 20
            print("Out of range, please enter a number between 1 and 20 as row number!")  
            NumRows = int(input("Enter number of rows in Grid: "))          

        NumCols = int(input("Enter number of columns in Grid: "))           
        while(NumCols<=2 or NumCols>20):                                    #while the value is not in between 3 and 20
            print("Out of range, please enter a number between 3 and 20 as column number!")  
            NumCols = int(input("Enter number of columns in Grid: ")) 
        
    #Getting number of blocks of each type by the user
    try: #Exception handling
        print(f"Enter your preferred number of Blocks(Park Lands, House Yards and Forests) such that the sum of Blocks is less than or equal to {NumRows*NumCols}: \n")
        
        NumOfParkLands = int(input("Enter number of Park Lands in the map: ")) 
        NumOfHouseYards = int(input("Enter number of House Yards in the map: "))
        NumOfForests = int(input("Enter number of Forests in the map:")) 
        print()
        while((NumOfParkLands+NumOfHouseYards+NumOfForests) != (NumRows*NumCols)):  #If total number is not equal to grid number                             
            print(f"Thats not matching with the full map size! Ideally you should enter your preferred number of Blocks(Park Lands, House Yards and Forests) such that the sum of Blocks is equal to {NumRows*NumCols}: \n")
            NumOfParkLands = int(input("Enter number of Park Lands in the map: ")) 
            NumOfHouseYards = int(input("Enter number of House Yards in the map: "))
            NumOfForests = int(input("Enter number of Forests in the map: "))  
    except ValueError: #If invalid input is given
        print("\nPlease only enter digits! \n")
        print(f"Enter your preferred number of Blocks(Park Lands, House Yards and Forests) such that the sum of Blocks is less than or equal to {NumRows*NumCols}: \n")
        
        NumOfParkLands = int(input("Enter number of Park Lands in the map: ")) 
        NumOfHouseYards = int(input("Enter number of House Yards in the map: "))
        NumOfForests = int(input("Enter number of Forests in the map:")) 
        print()
        while((NumOfParkLands+NumOfHouseYards+NumOfForests) != (NumRows*NumCols)):                               
            print(f"Thats not matching with the full map size! Ideally you should enter your preferred number of Blocks(Park Lands, House Yards and Forests) such that the sum of Blocks is equal to {NumRows*NumCols}: \n")
            NumOfParkLands = int(input("Enter number of Park Lands in the map: ")) 
            NumOfHouseYards = int(input("Enter number of House Yards in the map: "))
            NumOfForests = int(input("Enter number of Forests in the map: "))  
    
    #*Map and block configuration
    MapShape = (NumRows,NumCols)   #Mapshape stored 
    Blocks = [] #Empty list for  blocks
    
    #Creation of Blocks according to map size
    for y in range(NumRows):
        for x in range(NumCols):
            Blocks.append(Block((x*100,y*80))) 
            
#-------------------------------------------------------------------------------------------------------
    
    #BlockList Creations such that all blocks are placed in random places irrespective of the number of blocks
    BlockNoList = []  #Initial numbers of Blocks to be printed
    for i in range(NumRows*NumCols):
        BlockNoList.append(i)
    
    #Forest count number of RandomSample is selected from block list
    ForestBlockList = random.sample(BlockNoList, NumOfForests)
    
    #The selected list for forestlist is deleted from the 1st block list
    BlockNoList2 = list(set(BlockNoList)- set(ForestBlockList))    #converted back to list after set difference operation

    #ParkLand count number of RandomSample is selected from block list
    ParkLandBlockList = random.sample(BlockNoList2, NumOfParkLands) 
    
    #The selected list for ParkLandlist is deleted from the 2st block list
    BlockNoList3 = list(set(BlockNoList2)- set(ParkLandBlockList))
    
    #HouseYard count number of RandomSample is selected from block list
    HouseYardBlockList = random.sample(BlockNoList3, NumOfHouseYards)
    
#----------------------------------------------------------------------------------------------------------------------

    #Tree Position Creation for ParkLand
    #Limits in ParkLand such that trees don't overlap with other items 
    PLXLim1 = 8     
    PLXLim2 = 34
    PLYLim1 = 7
    PLYLim2 = 73
    
    #Getting user input for number of trees in parkland
    try:
        PLNoOfTrees = int(input("Enter number of trees(between 10 & 80) you want in a ParkLand Block: "))           
        while(PLNoOfTrees<=9 or PLNoOfTrees>80):                                    #while the value is not in between 10 and 80
            print("Out of range, please enter a number between 10 and 80!")  
            PLNoOfTrees = int(input("Enter number of trees(between 10 & 80) you want in a ParkLand Block:  ")) 
    except ValueError:
        print("\nPlease only enter digits! \n")
        PLNoOfTrees = int(input("Enter number of trees(between 10 & 80) you want in a ParkLand Block: "))           
        while(PLNoOfTrees<=9 or PLNoOfTrees>80):                                    #while the value is not in between 10 and 80
            print("Out of range, please enter a number between 10 and 80!")  
            PLNoOfTrees = int(input("Enter number of trees(between 10 & 80) you want in a ParkLand Block:  "))
        
    #Storing the x value Positions of trees
    PLTreePositionX = []
    for x in range(PLNoOfTrees):
        y = random.randint(PLXLim1 + 5 , PLXLim2 - 5) # limits +- half the largest tree Size so it stays on bound 
        PLTreePositionX.append(y)
        
    #Storing the y value Positions of trees
    PLTreePositionY = []
    for x in range(PLNoOfTrees):
        y = random.randint(PLYLim1 + 5 , PLYLim2 - 5) # limits +- half the largest tree Size so it stays on bound 
        PLTreePositionY.append(y)   
    
    #Tree Position Creation for HouseYard
    #Limits in HouseYard such that trees don't overlap with other items 
    HYXLim1 = 60
    HYXLim2 = 90
    HYYLim1 = 50
    HYYLim2 = 73
    
    #Getting user input for number of trees in houseyard
    try:
        HYNoOfTrees = int(input("Enter number of trees(between 10 & 80) you want in a HouseYard Block: "))           
        while(HYNoOfTrees<=9 or HYNoOfTrees>80):                                    #while the value is not in between 10 and 80
            print("Out of range, please enter a number between 10 and 80!")  
            HYNoOfTrees = int(input("Enter number of trees(between 10 & 80) you want in a HouseYard Block:  ")) 
    except ValueError:
        print("\nPlease only enter digits! \n")
        HYNoOfTrees = int(input("Enter number of trees(between 10 & 80) you want in a HouseYard Block: "))           
        while(HYNoOfTrees<=9 or HYNoOfTrees>80):                                    #while the value is not in between 10 and 80
            print("Out of range, please enter a number between 10 and 80!")  
            HYNoOfTrees = int(input("Enter number of trees(between 10 & 80) you want in a HouseYard Block:  ")) 
        
    #Storing the x value Positions of trees
    HYTreePositionX = []
    for x in range(HYNoOfTrees):
        y = random.randint(HYXLim1 + 5 , HYXLim2 - 5) # limits +- half the largest tree Size so it stays on bound 
        HYTreePositionX.append(y)
        
    #Storing the y value Positions of trees
    HYTreePositionY = []
    for x in range(HYNoOfTrees):
        y = random.randint(HYYLim1 + 5 , HYYLim2 - 5) # limits +- half the largest tree Size so it stays on bound 
        HYTreePositionY.append(y)
    
    #Tree Position Creation for Forest    
    #Limits in Forest such that trees don't overlap with other items 
    FXLim1 = 10
    FXLim2 = 90
    FYLim1 = 10
    FYLim2 = 70
    
    #Getting user input for number of trees in forests
    try:
        FNoOfTrees = int(input("Enter number of trees(between 10 & 100) you want in a Forest Block: "))           
        while(FNoOfTrees<=9 or FNoOfTrees>100):                            #while the value is not in between 10 and 80
            print("Out of range, please enter a number between 10 and 100!")  
            FNoOfTrees = int(input("Enter number of trees(between 10 & 100) you want in a Forest Block: ")) 
    except ValueError:
        print("\nPlease only enter digits! \n")
        FNoOfTrees = int(input("Enter number of trees(between 10 & 100) you want in a Forest Block: "))           
        while(FNoOfTrees<=9 or FNoOfTrees>100):                            #while the value is not in between 10 and 80
            print("Out of range, please enter a number between 10 and 100!")  
            FNoOfTrees = int(input("Enter number of trees(between 10 & 100) you want in a Forest Block: ")) 
        
    #Storing the x value Positions of trees
    FTreePositionX = []
    for x in range(FNoOfTrees):
        y = random.randint(FXLim1 + 5 , FXLim2 - 5) # limits +- half the largest tree Size so it stays on bound 
        FTreePositionX.append(y)
        
    #Storing the y value Positions of trees
    FTreePositionY = []
    for x in range(FNoOfTrees):
        y = random.randint(FYLim1 + 5 , FYLim2 - 5) # limits +- half the largest tree Size so it stays on bound 
        FTreePositionY.append(y)
    
    #Creation of size list for blocks
    NoOfTrees = [PLNoOfTrees,HYNoOfTrees, FNoOfTrees]

    PLTreeSize = []
    HYTreeSize = []
    FTreeSize = []
    TreeSizes = [PLTreeSize,HYTreeSize,FTreeSize ] #Nested lists to store sizes

    SizeList = [ 7, 8,10] #TreeSizes
    
    #Storing random tree sizes for each block type
    for x in range(len(TreeSizes)):         #In range of 3
        for y in range(NoOfTrees[x]):       #With each number of trees of blocks
            Size = random.choice(SizeList)  #Random size
            TreeSizes[x].append(Size)       #Append to relevant list
            
    #Creation of RGBCol for tree list      
    Shade1 = np.asarray(mcolors.to_rgb("aquamarine"))
    Shade2 = np.asarray(mcolors.to_rgb("greenyellow"))
    Shade3 = np.asarray(mcolors.to_rgb("paleturquoise")) 
    GreenShadeList = [Shade1, Shade2, Shade3]
    
    #List of colour lists of each block type
    RGBColPL =[]
    RGBColHY =[]
    RGBColF =[]
    RGBCols =[RGBColPL, RGBColHY, RGBColF]
    
    #Storing colours in respective lists
    for x in range(len(TreeSizes)):                 #In range of 3
        for y in range(NoOfTrees[x]):               #With each number of trees of blocks
            Colour = random.choice(GreenShadeList)  #Random color
            RGBCols[x].append(Colour)               #Append to relevant list
    
    #Creating and storing hut colours 
    C1 = np.asarray(mcolors.to_rgb("lightpink"))
    C2 = np.asarray(mcolors.to_rgb("plum"))
    HutColourList = [C1, C2] 
    
    #Garden Plant Selection
    print("\nNow lets select the type of plants you want in your HomeGardens:\n")
    PlantChoice = input("Enter 's' for strong plants, 'f' for fresh plants and 'd' for dried plants: ")
    if PlantChoice == "s":
        PlantFileName = "StrongPlants.csv"
    elif PlantChoice == "f":
        PlantFileName = "FreshPlants.csv"
    elif PlantChoice == "d":
        PlantFileName = "DriedPlants.csv"  
    #If a wrong selection is given, asking again             
    while(PlantChoice != 's' and PlantChoice != 'f' and PlantChoice != 'd'):  
        print("\nThere is no file for that selection! Please enter a valid letter!\n")  
        PlantChoice = input("Enter 's' for strong plants, 'f' for fresh plants and 'd' for dried plants: ")
        if PlantChoice == 's':
            PlantFileName = "StrongPlants.csv"
        elif PlantChoice == 'f':
            PlantFileName = "FreshPlants.csv"
        elif PlantChoice == 'd':
            PlantFileName = "DriedPlants.csv"
            
    
    #Snow Density Selection
    print("\nFinally please select the nature of snow you want in the simulation:\n")
    SnowChoice = input("Enter 'l' for light Snow, 'm' for medium Snow and 'h' for heavy Snow: ")
    if SnowChoice == "l":
        NoOfSnow = 15
    elif SnowChoice == "m":
        NoOfSnow = 30
    elif SnowChoice == "h":
        NoOfSnow = 50
    #If a wrong selection is given, asking again             
    while(SnowChoice != 'l' and SnowChoice != 'm' and SnowChoice != 'h'):  
        print("\nThere is no nature for that selection! Please enter a valid letter!\n")  
        SnowChoice = input("Enter 's' for strong plants, 'f' for fresh plants and 'd' for dried plants: ")
        if SnowChoice == "l":
            NoOfSnow = 15
        elif SnowChoice == "m":
            NoOfSnow = 30
        elif SnowChoice == "h":
            NoOfSnow = 50

#----------------------------------------------------------------------------------------------------------------------

    #Creation of EnvTemp Change
    t = np.arange(1,26)      #range of values from 1 to 24
    Temp = norm.pdf(t, 13, 6) # finding the normal distributed values for temperature with mean 13 and sd 6
    TempChange = np.round(Temp * 250, decimals= 1) # multiplying the values by 250 to get a considerable low figure for snow and rounding off to 1 decimal.
    EnvTemp = {}  #Empty Dict

    for time in range(1, 25): # from 1 to 24 values
        EnvTemp[time] = TempChange[time]  # assign data from the array
    
    #Creation of Figure
    fig = plt.figure(layout = "constrained", figsize = (22, 8))
    spec = fig.add_gridspec(ncols=2, nrows = 2) #Specifies subplot layout
    
    #Lists to hold average values of total block type temps
    TotalPLAvgTempValList = []
    TotalHYAvgTempValList = []
    TotalFAvgTempValList = []
    TotalMapAvgTempList = []
    TimeList = [] #As x values of the Graph
    
    ##MAIN LOOP##
    for t in range(1,25):
        #Get environment temperature value from the dictionary
        EnvTemperature = EnvTemp[t]
        
        #Subplot 1 (RGB)
        fig.add_subplot(spec[0,0])
        
        #Lists to hold Average Temperature Values of each block
        ParkLandAvgTempList = []
        HouseYardAvgTempList = []
        ForestAvgTempList = []
        
        #For number in Park lands list, create ParkLands
        for x in range(NumOfParkLands):
            ParkLand(ParkLandBlockList[x],Blocks,EnvTemperature, PLTreePositionX, PLTreePositionY, PLNoOfTrees, PLTreeSize, RGBColPL,HutColourList, t, NoOfSnow).RGBBlock()
            AvgTempValPl = round(ParkLand(ParkLandBlockList[x],Blocks,EnvTemperature, PLTreePositionX, PLTreePositionY, PLNoOfTrees, PLTreeSize, RGBColPL,HutColourList, t, NoOfSnow).GetAverageThermal(), 1) #Average Temp of 1 ParkLand and round to 1 decimal
            ParkLandAvgTempList.append(AvgTempValPl) # Append the current average temperature to the list
             
        #For number in HouseYards list, create HouseYards
        for x in range(NumOfHouseYards):
            HouseYard(HouseYardBlockList[x],Blocks,EnvTemperature, HYTreePositionX, HYTreePositionY,HYNoOfTrees, HYTreeSize, RGBColHY, t, PlantFileName, NoOfSnow).RGBBlock()
            AvgTempValHY = round(HouseYard(HouseYardBlockList[x],Blocks,EnvTemperature, HYTreePositionX, HYTreePositionY,HYNoOfTrees, HYTreeSize, RGBColHY, t, PlantFileName, NoOfSnow).GetAverageThermal(), 1) #Average Temp of 1 HouseYard and round to 1 decimal
            HouseYardAvgTempList.append(AvgTempValHY) # Append the current average temperature to the list
            
        #For number in Forests list, create Forests
        for x in range(NumOfForests):
            Forest(ForestBlockList[x],Blocks,EnvTemperature, FTreePositionX, FTreePositionY,FNoOfTrees, FTreeSize, RGBColF, t, NoOfSnow).RGBBlock()
            AvgTempValF = round(Forest(ForestBlockList[x],Blocks,EnvTemperature, FTreePositionX, FTreePositionY,FNoOfTrees, FTreeSize, RGBColF, t, NoOfSnow).GetAverageThermal(), 1) #Average Temp of 1 HouseYard and round to 1 decimal
            ForestAvgTempList.append(AvgTempValF) # Append the current average temperature to the list
        plt.title("RGB View of the Map")
        plt.xticks([]) #removing x y values in plot
        plt.yticks([])
        plt.imshow(GenerateImageRGB(Blocks, MapShape))
        
        #Subplot 2 (Thermal)
        #plt.subplot(122)
        fig.add_subplot(spec[0,1])
        
        #For number in Park lands list, create ParkLands
        for x in range(NumOfParkLands):
            ParkLand(ParkLandBlockList[x],Blocks,EnvTemperature, PLTreePositionX, PLTreePositionY, PLNoOfTrees, PLTreeSize, RGBColPL, HutColourList, t, NoOfSnow).ThermalBlock()
            
        #For number in HouseYards list, create HouseYards
        for x in range(NumOfHouseYards):
            HouseYard(HouseYardBlockList[x],Blocks,EnvTemperature, HYTreePositionX, HYTreePositionY, HYNoOfTrees, HYTreeSize, RGBColHY, t, PlantFileName, NoOfSnow).ThermalBlock()
            
        #For number in Forests list, create Forests
        for x in range(NumOfForests):
            Forest(ForestBlockList[x],Blocks,EnvTemperature, FTreePositionX, FTreePositionY, FNoOfTrees, FTreeSize, RGBColF, t, NoOfSnow).ThermalBlock()
        plt.title(f"Thermal View of the Map")
        
        plt.xticks([]) #removing x y values in plot
        plt.yticks([])
        plt.imshow(GenerateImageThermal(Blocks, MapShape), vmin=0, vmax=50, cmap = "plasma")
        plt.colorbar(shrink = 0.8)
        
        #Subplot with multiple curves
        fig.add_subplot(spec[1,0])

        TimeList.append(t) #List for the time for the plot creation

        #Average of total block types
        TotalPLAvgTempVal = round(sum(ParkLandAvgTempList)/len(ParkLandAvgTempList),1)
        TotalPLAvgTempValList.append(TotalPLAvgTempVal)
        
        TotalHYAvgTempVal = round(sum(HouseYardAvgTempList)/len(HouseYardAvgTempList),1)
        TotalHYAvgTempValList.append(TotalHYAvgTempVal)
        
        TotalFAvgTempVal = round(sum(ForestAvgTempList)/len(ForestAvgTempList),1)
        TotalFAvgTempValList.append(TotalFAvgTempVal)
        
        #Average of total map temp
        TotalMapAvgTempVal = round((TotalPLAvgTempVal + TotalHYAvgTempVal + TotalFAvgTempVal)/ 3 ,1)
        TotalMapAvgTempList.append(TotalMapAvgTempVal)    
        
        #Plotting each line graph
        #Parkland Avg
        plt.plot(TimeList, TotalPLAvgTempValList, label= "ParkLand Avg.", linestyle = "dashdot", marker = 'o')
        #HouseYard Avg
        plt.plot(TimeList, TotalHYAvgTempValList, label= "HouseYard Avg.", linestyle = "dotted", marker = 'o')
        #Forest Avg
        plt.plot(TimeList, TotalFAvgTempValList, label= "Forest Avg.", linestyle = "dashed", marker = 'o')
        #Fullmap Avg
        plt.plot(TimeList, TotalMapAvgTempList, label= "Total Map Avg.", linestyle = "solid", marker = 'x', color = "purple")
        
        plt.legend()
        plt.title("Plotted Temperatures of the Simulation")
        plt.xlabel("Time (Hours)")
        plt.ylabel("Temperature (Celsius)")
        
        #Subplot of Thermal Analysis
        fig.add_subplot(spec[1,1])
        #Title
        plt.text(0.25, 0.9,f"THERMAL ANALYTICAL STATS. @{t}:00", fontsize = 12, fontstyle = "oblique" ,bbox = dict(facecolor = "gold", alpha = 0.5, boxstyle = "round" ))
        
        plt.text(0.05, 0.75,f" Average Temperature of :", fontsize = 12, fontstyle = "oblique" ,bbox = dict(facecolor = "grey", alpha = 0.5, boxstyle = "round"))
        
        #Total Block Averages
        plt.text(0.2, 0.6,f"-->{NumOfParkLands} ParkLand/s is {TotalPLAvgTempVal} Celsius", fontsize = 11, fontstyle = "oblique" ,bbox = dict(facecolor = "grey", alpha = 0.5, boxstyle = "round"))
        
        plt.text(0.2, 0.45,f"-->{NumOfHouseYards} HouseYard/s is {TotalHYAvgTempVal} Celsius", fontsize = 11, fontstyle = "oblique" ,bbox = dict(facecolor = "grey", alpha = 0.5, boxstyle = "round"))
        
        plt.text(0.2, 0.3,f"-->{NumOfForests} Forest/s is {TotalFAvgTempVal} Celsius", fontsize = 11, fontstyle = "oblique" ,bbox = dict(facecolor = "grey", alpha = 0.5, boxstyle = "round"))
        
        plt.text(0.1, 0.15,f" *** Average Temperature of Full Map = {TotalMapAvgTempVal} Celsius ***", fontsize = 12, fontstyle = "oblique" ,bbox = dict(facecolor = "purple", alpha = 0.3, boxstyle = "round"))
        plt.xticks([]) #removing x y values in plot
        plt.yticks([])
        
        #Super title
        plt.suptitle(f"WELCOME TO THE ULTIMATE THERMAL SIMUALTION!\nToday is a Snow Day and now the time is {t}:00 ", bbox = dict(facecolor = "red", alpha = 0.3, boxstyle = "round"),fontstyle = "oblique", fontsize = 12)
        plt.pause(0.01)  #pause for 0.2 sec
        plt.clf()     #close the plot
    plt.close() #Close the main simulation
    
    #Creation of the REPORT
    #Adding the figure
    fig = plt.figure(layout = "constrained",figsize = (22, 8)) # layout constrained and fig size open in full screen
    spec = fig.add_gridspec(ncols=1, nrows = 2)
    
    #Details of the report
    fig.add_subplot(spec[0,0])
    
    #Title
    plt.text(0.064, 0.85,f"GENERAL INFORMATION", fontsize = 15, fontstyle = "oblique" ,bbox = dict(facecolor = "skyblue", alpha = 0.5, boxstyle = "round" ))
    
    plt.text(0.064, 0.15,f" Time Duration : 24 hours \n Weather : Snow \n\n Number of ParkLands : {NumOfParkLands} \n Number of HouseYards : {NumOfHouseYards} \n Number of Forests : {NumOfForests}", fontsize = 13, fontstyle = "oblique" ,bbox = dict(facecolor = "grey", alpha = 0.5, boxstyle = "round"))
    
    plt.text(0.422, 0.811,"                           THERMAL STATISTICS                           ", fontsize = 15, fontstyle = "oblique" ,bbox = dict(facecolor = "skyblue", alpha = 0.5, boxstyle = "round" ))
    
    #Parkland info
    plt.text(0.388, 0.632,f"Park Land", fontsize = 14, fontstyle = "oblique" ,bbox = dict(facecolor = "skyblue", alpha = 0.5, boxstyle = "round" ))
    plt.text(0.288, 0.452,f"Max Temp.: {max(TotalPLAvgTempValList)} celsius @ {TotalPLAvgTempValList.index(max(TotalPLAvgTempValList))+1}:00", fontsize = 12, fontstyle = "oblique" ,bbox = dict(facecolor = "grey", alpha = 0.5, boxstyle = "round"))
    
    plt.text(0.288, 0.302,f"Min Temp.: {min(TotalPLAvgTempValList)} celsius @ {TotalPLAvgTempValList.index(min(TotalPLAvgTempValList))+1}:00", fontsize = 12, fontstyle = "oblique" ,bbox = dict(facecolor = "grey", alpha = 0.5, boxstyle = "round"))
    
    plt.text(0.288, 0.152,f"Avg Temp. : {round(sum(TotalPLAvgTempValList)/len(TotalPLAvgTempValList),1)} celsius", fontsize = 12, fontstyle = "oblique" ,bbox = dict(facecolor = "grey", alpha = 0.5, boxstyle = "round"))
    
    #HouseYard Info
    plt.text(0.547, 0.632,f"HouseYard", fontsize = 14, fontstyle = "oblique" ,bbox = dict(facecolor = "skyblue", alpha = 0.5, boxstyle = "round" ))
    
    plt.text(0.518, 0.452,f"{max(TotalHYAvgTempValList)} celsius @ {TotalHYAvgTempValList.index(max(TotalHYAvgTempValList))+1}:00", fontsize = 12, fontstyle = "oblique" ,bbox = dict(facecolor = "grey", alpha = 0.5, boxstyle = "round"))
    
    plt.text(0.518, 0.302,f"{min(TotalHYAvgTempValList)} celsius @ {TotalHYAvgTempValList.index(min(TotalHYAvgTempValList))+1}:00", fontsize = 12, fontstyle = "oblique" ,bbox = dict(facecolor = "grey", alpha = 0.5, boxstyle = "round"))
    
    plt.text(0.518, 0.152,f"{round(sum(TotalHYAvgTempValList)/len(TotalHYAvgTempValList),1)} celsius", fontsize = 12, fontstyle = "oblique" ,bbox = dict(facecolor = "grey", alpha = 0.5, boxstyle = "round"))
    
    #Forest Info
    plt.text(0.702, 0.632,f"Forest", fontsize = 14, fontstyle = "oblique" ,bbox = dict(facecolor = "skyblue", alpha = 0.5, boxstyle = "round" ))
    
    plt.text(0.672, 0.452,f"{max(TotalFAvgTempValList)} celsius @ {TotalFAvgTempValList.index(max(TotalFAvgTempValList))+1}:00", fontsize = 12, fontstyle = "oblique" ,bbox = dict(facecolor = "grey", alpha = 0.5, boxstyle = "round"))
    
    plt.text(0.672, 0.302,f"{min(TotalFAvgTempValList)} celsius @ {TotalFAvgTempValList.index(min(TotalFAvgTempValList))+1}:00", fontsize = 12, fontstyle = "oblique" ,bbox = dict(facecolor = "grey", alpha = 0.5, boxstyle = "round"))
    
    plt.text(0.672, 0.152,f"{round(sum(TotalFAvgTempValList)/len(TotalFAvgTempValList),1)} celsius", fontsize = 12, fontstyle = "oblique" ,bbox = dict(facecolor = "grey", alpha = 0.5, boxstyle = "round"))
    
    #FullMap Info
    plt.text(0.856, 0.632,f"Full Map", fontsize = 14, fontstyle = "oblique" ,bbox = dict(facecolor = "Red", alpha = 0.5, boxstyle = "round" ))
    
    plt.text(0.826, 0.452,f"{max(TotalMapAvgTempList)} celsius @ {TotalMapAvgTempList.index(max(TotalMapAvgTempList))+1}:00", fontsize = 12, fontstyle = "oblique" ,bbox = dict(facecolor = "gold", alpha = 0.5, boxstyle = "round"))
    
    plt.text(0.826, 0.302,f"{min(TotalMapAvgTempList)} celsius @ {TotalMapAvgTempList.index(min(TotalMapAvgTempList))+1}:00", fontsize = 12, fontstyle = "oblique" ,bbox = dict(facecolor = "gold", alpha = 0.5, boxstyle = "round"))
    
    plt.text(0.826, 0.152,f"{round(sum(TotalMapAvgTempList)/len(TotalMapAvgTempList),1)} celsius", fontsize = 12, fontstyle = "oblique" ,bbox = dict(facecolor = "gold", alpha = 0.5, boxstyle = "round"))
    
    plt.xticks([]) #removing x y values in plot
    plt.yticks([])
    
    #Graph of the temperature
    fig.add_subplot(spec[1,0])
    plt.plot(TimeList, TotalPLAvgTempValList, label= "ParkLand Avg.", linestyle = "dashdot", marker = 'o')
    plt.plot(TimeList, TotalHYAvgTempValList, label= "HouseYard Avg.", linestyle = "dotted", marker = 'o')  
    plt.plot(TimeList, TotalFAvgTempValList, label= "Forest Avg.", linestyle = "dashed", marker = 'o')  
    plt.plot(TimeList, TotalMapAvgTempList, label= "Total Map Avg.", linestyle = "solid", marker = 'x', color = "purple")
        
    plt.legend()
    plt.title("Plotted Temperatures for the Simulation of 24 hours!")
    plt.xlabel("Time (Hours)")
    plt.ylabel("Temperature (Celsius)")
    plt.suptitle("THERMAL ANALYSIS REPORT", fontsize = 16, fontstyle = "oblique" ,bbox = dict(facecolor = "gold", alpha = 0.5, boxstyle = "round" ))
    
    #Button creation to save the report
    BtnAxe1 = plt.axes([0.89, 0.0000000000001, 0.08, 0.06]) # Position and size (left,bottom, width, height) of the button
    ReportButton = Button(BtnAxe1, "Save Report", color = "darkgrey")
    ReportButton.on_clicked(SaveReport)
    
    #Button creation to exit the report
    BtnAxe2 = plt.axes([0.83, 0.0000000000001, 0.038, 0.06]) # Position and size (left,bottom, width, height) of the button
    ExitButton = Button(BtnAxe2, "Exit", color = "darkgrey")
    ExitButton.on_clicked(Exit)

    #Button creation to go to sunny
    BtnAxe3 = plt.axes([0.73, 0.0000000000001, 0.038, 0.06]) # Position and size (left,bottom, width, height) of the button
    SunnyButton = Button(BtnAxe3, "Sunny", color = "darkgrey")
    SunnyButton.on_clicked(GoToSunny)

    
    plt.show()

if __name__ == "__main__":
    main()
    
