'''
testenv2.py - testing tree addition with single random pos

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
'''
import random
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
from scipy.stats import norm
import time

from canopy import *

def GenerateImageRGB(b, MShape):
    Grid = np.ones((MShape[0]*80, MShape[1]*100, 3))  # 80 x 100 Grid with colour map of 7.5
    
    for Block in b:
        (CxStart,RyStart) = Block.GetTopLeft() # x,y mapping to column,row
        Grid[RyStart:RyStart+80,CxStart:CxStart+100,:] = Block.GenerateImageRGB()[:,:,:]
    return Grid
    
def GenerateImageDarkRGB(b, MShape):
    Grid = np.ones((MShape[0]*80, MShape[1]*100, 3))  # 80 x 100 Grid with colour map of 7.5
    
    for Block in b:
        (CxStart,RyStart) = Block.GetTopLeft() # x,y mapping to column,row
        Grid[RyStart:RyStart+80,CxStart:CxStart+100,:] = Block.GenerateImageDarkRGB()[:,:,:]
    return Grid
    
def GenerateImageThermal(b, MShape):
    Grid = np.ones((MShape[0]*80, MShape[1]*100)) * 5  # 80 x 100 Grid with colour map of 7.5
    
    for Block in b:
        (CxStart,RyStart) = Block.GetTopLeft() # x,y mapping to column,row
        Grid[RyStart:RyStart+80,CxStart:CxStart+100] = Block.GenerateImageThermal()[:,:]
    return Grid

def main():
    NumRows = int(input("Enter number of rows in Grid: "))            
    while(NumRows<=0 or NumRows>20):                                    #while the value is not in between 1 and 20
        print("Out of range, please enter a number between 5 and 20!")  
        NumRows = int(input("Enter number of rows in Grid: "))          

    NumCols = int(input("Enter number of columns in Grid: "))           
    while(NumCols<=0 or NumCols>20):                                    #while the value is not in between 1 and 20
        print("Out of range, please enter a number between 5 and 20!")  
        NumCols = int(input("Enter number of columns in Grid: ")) 
        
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
    MapShape = (NumRows,NumCols)    
    Blocks = []
    
    #Creation of Blocks according to map size
    for y in range(NumRows):
        for x in range(NumCols):
            Blocks.append(Block((x*100,y*80))) 
            
#----------------------------------------------------------------------------------------------------------------------------------
    
    #BlockList Creations
    BlockNoList = []  #Initial numbers of Blocks to be printed
    for i in range(NumRows*NumCols):
        BlockNoList.append(i)
    print(BlockNoList)
    
    #Forest count number of RandomSample is selected from block list
    ForestBlockList = random.sample(BlockNoList, NumOfForests)
    print(ForestBlockList)
    
    #The selected list for forestlist is deleted from the 1st block list
    BlockNoList2 = list(set(BlockNoList)- set(ForestBlockList))    #converted back to list after set difference operation
    print(BlockNoList2)
    
    #ParkLand count number of RandomSample is selected from block list
    ParkLandBlockList = random.sample(BlockNoList2, NumOfParkLands) 
    print(ParkLandBlockList)
    
    #The selected list for ParkLandlist is deleted from the 2st block list
    BlockNoList3 = list(set(BlockNoList2)- set(ParkLandBlockList))
    print(BlockNoList3)
    
    #HouseYard count number of RandomSample is selected from block list
    HouseYardBlockList = random.sample(BlockNoList3, NumOfHouseYards)
    print(HouseYardBlockList)
    
#----------------------------------------------------------------------------------------------------------------------

    #Tree Position Creation for ParkLand
    PLXLim1 = 8
    PLXLim2 = 34
    PLYLim1 = 7
    PLYLim2 = 73
                               
    PLNoOfTrees = 40
    #Storing the x value Positions of trees
    PLTreePositionX = []
    for x in range(PLNoOfTrees):
        y = random.randint(PLXLim1 + 3 , PLXLim2 - 3) # limits +- half the largest tree Size so it stays on bound 
        PLTreePositionX.append(y)
        
    #Storing the y value Positions of trees
    PLTreePositionY = []
    for x in range(PLNoOfTrees):
        y = random.randint(PLYLim1 + 3 , PLYLim2 - 3) # limits +- half the largest tree Size so it stays on bound 
        PLTreePositionY.append(y)   
    
    #Tree Position Creation for HouseYard
    #Position limits(boundary of trees)
    HYXLim1 = 60
    HYXLim2 = 90
    HYYLim1 = 50
    HYYLim2 = 73
        
    HYNoOfTrees = 10
        
    #Storing the x value Positions of trees
    HYTreePositionX = []
    for x in range(HYNoOfTrees):
        y = random.randint(HYXLim1 + 4 , HYXLim2 - 4) # limits +- half the largest tree Size so it stays on bound 
        HYTreePositionX.append(y)
        
    #Storing the y value Positions of trees
    HYTreePositionY = []
    for x in range(HYNoOfTrees):
        y = random.randint(HYYLim1 + 4 , HYYLim2 - 4) # limits +- half the largest tree Size so it stays on bound 
        HYTreePositionY.append(y)
    
    #Tree Position Creation for Forest    
    #Position limits(boundary of trees)
    FXLim1 = 10
    FXLim2 = 90
    FYLim1 = 10
    FYLim2 = 70
        
    FNoOfTrees = 100
        
    #Storing the x value Positions of trees
    FTreePositionX = []
    for x in range(FNoOfTrees):
        y = random.randint(FXLim1 + 4 , FXLim2 - 4) # limits +- half the largest tree Size so it stays on bound 
        FTreePositionX.append(y)
        
    #Storing the y value Positions of trees
    FTreePositionY = []
    for x in range(FNoOfTrees):
        y = random.randint(FYLim1 + 4 , FYLim2 - 4) # limits +- half the largest tree Size so it stays on bound 
        FTreePositionY.append(y)
    
    #Creation of size list for blocks
    NoOfTrees = [PLNoOfTrees,HYNoOfTrees, FNoOfTrees]

    PLTreeSize = []
    HYTreeSize = []
    FTreeSize = []
    TreeSizes = [PLTreeSize,HYTreeSize,FTreeSize ]

    SizeList = [ 5, 6, 8]
    
    for x in range(len(TreeSizes)):         #In range of 3
        for y in range(NoOfTrees[x]):       #With each number of trees of blocks
            Size = random.choice(SizeList)  #Random size
            TreeSizes[x].append(Size)       #Append to relevant list
            
    #Creation of RGBCol for tree list      
    Shade1 = np.asarray(mcolors.to_rgb("palegreen"))
    Shade2 = np.asarray(mcolors.to_rgb("greenyellow"))
    Shade3 = np.asarray(mcolors.to_rgb("mediumspringgreen"))
    Shade4 = np.asarray(mcolors.to_rgb("forestgreen"))  
    GreenShadeList = [Shade1, Shade2, Shade3, Shade4]
    
    RGBColPL =[]
    RGBColHY =[]
    RGBColF =[]
    RGBCols =[RGBColPL, RGBColHY, RGBColF]
    
    for x in range(len(TreeSizes)):                 #In range of 3
        for y in range(NoOfTrees[x]):               #With each number of trees of blocks
            Colour = random.choice(GreenShadeList)  #Random color
            RGBCols[x].append(Colour)               #Append to relevant list


#----------------------------------------------------------------------------------------------------------------------

    #Creation of EnvTemp Change
    t = np.arange(1,26)      #range of values from 1 to 24
    Temp = norm.pdf(t, 13, 6) # finding the normal distributed values for temperature with mean 13 and sd 6
    TempChange = np.round(Temp * 500, decimals= 1) # multiplying the values by 500 to get a considerable figure and rounding off to 1 decimal.
    EnvTemp = {}  #Empty Dict

    for time in range(1, 25): # from 1 to 24 values
        EnvTemp[time] = TempChange[time]  # assign data from the array
     
    C1 = np.asarray(mcolors.to_rgb("lightpink"))
    C2 = np.asarray(mcolors.to_rgb("plum"))
    C3 = np.asarray(mcolors.to_rgb("thistle"))
    HutColourList = []   
    for x in range(2):
        HutColour = random.choice([C1, C2, C3])
        HutColourList.append(HutColour)
    
    for t in range(1,25):
        print(f"Time is {t}:00")
        plt.title(f"Time is {t}:00")
        EnvTemperature = EnvTemp[t]
        
        #Subplot 1 (RGB)

        
        if t>1 and t<6:
            plt.subplot(121)
            #For number in Park lands list, create ParkLands
            for x in range(NumOfParkLands):
                ParkLand(ParkLandBlockList[x],Blocks,EnvTemperature, PLTreePositionX, PLTreePositionY, PLNoOfTrees, PLTreeSize, RGBColPL,HutColourList).DarkRGBBlock()
            
            #For number in HouseYards list, create HouseYards
            for x in range(NumOfHouseYards):
                HouseYard(HouseYardBlockList[x],Blocks,EnvTemperature, HYTreePositionX, HYTreePositionY,HYNoOfTrees, HYTreeSize, RGBColHY).DarkRGBBlock()
            
            #For number in Forests list, create Forests
            for x in range(NumOfForests):
                Forest(ForestBlockList[x],Blocks,EnvTemperature, FTreePositionX, FTreePositionY,FNoOfTrees, FTreeSize, RGBColF).DarkRGBBlock()
            
            plt.imshow(GenerateImageDarkRGB(Blocks, MapShape))
            
            plt.subplot(122)
            for x in range(NumOfParkLands):
                ParkLand(ParkLandBlockList[x],Blocks,EnvTemperature, PLTreePositionX, PLTreePositionY, PLNoOfTrees, PLTreeSize, RGBColPL, HutColour).ThermalBlock()
                
            #For number in HouseYards list, create HouseYards
            for x in range(NumOfHouseYards):
                HouseYard(HouseYardBlockList[x],Blocks,EnvTemperature, HYTreePositionX, HYTreePositionY, HYNoOfTrees, HYTreeSize, RGBColHY).ThermalBlock()
                
            #For number in Forests list, create Forests
            for x in range(NumOfForests):
                Forest(ForestBlockList[x],Blocks,EnvTemperature, FTreePositionX, FTreePositionY, FNoOfTrees, FTreeSize, RGBColF).ThermalBlock()
          
            plt.imshow(GenerateImageThermal(Blocks, MapShape), vmin=0, vmax=50, cmap = "plasma")
            plt.colorbar()
        elif t>6 and t<18:    
            plt.subplot(121)
            #For number in Park lands list, create ParkLands
            for x in range(NumOfParkLands):
                ParkLand(ParkLandBlockList[x],Blocks,EnvTemperature, PLTreePositionX, PLTreePositionY, PLNoOfTrees, PLTreeSize, RGBColPL,HutColourList).RGBBlock()
                
            #For number in HouseYards list, create HouseYards
            for x in range(NumOfHouseYards):
                HouseYard(HouseYardBlockList[x],Blocks,EnvTemperature, HYTreePositionX, HYTreePositionY,HYNoOfTrees, HYTreeSize, RGBColHY).RGBBlock()
                
            #For number in Forests list, create Forests
            for x in range(NumOfForests):
                Forest(ForestBlockList[x],Blocks,EnvTemperature, FTreePositionX, FTreePositionY,FNoOfTrees, FTreeSize, RGBColF).RGBBlock()
            
            plt.imshow(GenerateImageRGB(Blocks, MapShape))
            
            plt.subplot(122)
        
             #For number in Park lands list, create ParkLands
            for x in range(NumOfParkLands):
                ParkLand(ParkLandBlockList[x],Blocks,EnvTemperature, PLTreePositionX, PLTreePositionY, PLNoOfTrees, PLTreeSize, RGBColPL, HutColour).ThermalBlock()
                
            #For number in HouseYards list, create HouseYards
            for x in range(NumOfHouseYards):
                HouseYard(HouseYardBlockList[x],Blocks,EnvTemperature, HYTreePositionX, HYTreePositionY, HYNoOfTrees, HYTreeSize, RGBColHY).ThermalBlock()
                
            #For number in Forests list, create Forests
            for x in range(NumOfForests):
                Forest(ForestBlockList[x],Blocks,EnvTemperature, FTreePositionX, FTreePositionY, FNoOfTrees, FTreeSize, RGBColF).ThermalBlock()
          
            plt.imshow(GenerateImageThermal(Blocks, MapShape), vmin=0, vmax=50, cmap = "plasma")
            plt.colorbar()
        else:
            plt.subplot(121)
            #For number in Park lands list, create ParkLands
            for x in range(NumOfParkLands):
                ParkLand(ParkLandBlockList[x],Blocks,EnvTemperature, PLTreePositionX, PLTreePositionY, PLNoOfTrees, PLTreeSize, RGBColPL,HutColourList).DarkRGBBlock()
            
            #For number in HouseYards list, create HouseYards
            for x in range(NumOfHouseYards):
                HouseYard(HouseYardBlockList[x],Blocks,EnvTemperature, HYTreePositionX, HYTreePositionY,HYNoOfTrees, HYTreeSize, RGBColHY).DarkRGBBlock()
            
            #For number in Forests list, create Forests
            for x in range(NumOfForests):
                Forest(ForestBlockList[x],Blocks,EnvTemperature, FTreePositionX, FTreePositionY,FNoOfTrees, FTreeSize, RGBColF).DarkRGBBlock()
            
            plt.imshow(GenerateImageDarkRGB(Blocks, MapShape))
            
            plt.subplot(122)
            for x in range(NumOfParkLands):
                ParkLand(ParkLandBlockList[x],Blocks,EnvTemperature, PLTreePositionX, PLTreePositionY, PLNoOfTrees, PLTreeSize, RGBColPL, HutColour).ThermalBlock()
                
            #For number in HouseYards list, create HouseYards
            for x in range(NumOfHouseYards):
                HouseYard(HouseYardBlockList[x],Blocks,EnvTemperature, HYTreePositionX, HYTreePositionY, HYNoOfTrees, HYTreeSize, RGBColHY).ThermalBlock()
                
            #For number in Forests list, create Forests
            for x in range(NumOfForests):
                Forest(ForestBlockList[x],Blocks,EnvTemperature, FTreePositionX, FTreePositionY, FNoOfTrees, FTreeSize, RGBColF).ThermalBlock()
          
            plt.imshow(GenerateImageThermal(Blocks, MapShape), vmin=0, vmax=50, cmap = "plasma")
            plt.colorbar()
        
     
        
        plt.pause(1)  #pause for 1 sec
        plt.clf()     #close the plot
        
plt.show()

if __name__ == "__main__":
    main()
    
