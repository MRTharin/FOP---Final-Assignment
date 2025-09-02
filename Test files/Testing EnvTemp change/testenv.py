'''
maindemo.py - Code for practest3 task 4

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
'''
import random
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as colors
from scipy.stats import norm
import time

from canopy import *

def GenerateImageRGB(b, MShape):
    Grid = np.ones((MShape[0]*80, MShape[1]*100, 3))  # 80 x 100 Grid with colour map of 7.5
    
    for Block in b:
        (CxStart,RyStart) = Block.GetTopLeft() # x,y mapping to column,row
        Grid[RyStart:RyStart+80,CxStart:CxStart+100,:] = Block.GenerateImageRGB()[:,:,:]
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
    
    #Creation of EnvTemp Change
    t = np.arange(1,26)      #range of values from 1 to 24
    Temp = norm.pdf(t, 13, 6) # finding the normal distributed values for temperature with mean 13 and sd 6
    TempChange = np.round(Temp * 500, decimals= 1) # multiplying the values by 500 to get a considerable figure and rounding off to 1 decimal.
    EnvTemp = {}  #Empty Dict

    for time in range(1, 25): # from 1 to 24 values
        EnvTemp[time] = TempChange[time]  # assign data from the array
        
    for t in range(1,24):
        print(f"Time is {t}:00")
        EnvTemperature = EnvTemp[t]
        #Subplot 1 (RGB)
        plt.subplot(121)
        
        #For number in Park lands list, create ParkLands
        for x in range(NumOfParkLands):
            ParkLand(ParkLandBlockList[x],Blocks,EnvTemperature).RGBBlock()
            
        #For number in HouseYards list, create HouseYards
        for x in range(NumOfHouseYards):
            HouseYard(HouseYardBlockList[x],Blocks,EnvTemperature).RGBBlock()
            
        #For number in Forests list, create Forests
        for x in range(NumOfForests):
            Forest(ForestBlockList[x],Blocks,EnvTemperature).RGBBlock()

        plt.imshow(GenerateImageRGB(Blocks, MapShape))
        
        #Subplot 2 (Thermal)
        plt.subplot(122)
        
         #For number in Park lands list, create ParkLands
        for x in range(NumOfParkLands):
            ParkLand(ParkLandBlockList[x],Blocks,EnvTemperature).ThermalBlock()
            
        #For number in HouseYards list, create HouseYards
        for x in range(NumOfHouseYards):
            HouseYard(HouseYardBlockList[x],Blocks,EnvTemperature).ThermalBlock()
            
        #For number in Forests list, create Forests
        for x in range(NumOfForests):
            Forest(ForestBlockList[x],Blocks,EnvTemperature).ThermalBlock()
      

        plt.imshow(GenerateImageThermal(Blocks, MapShape), vmin=0, vmax=50, cmap = "plasma")
        plt.colorbar()
        plt.pause(1)  #pause for 1 sec
        plt.clf()     #close the plot
plt.show()

if __name__ == "__main__":
    main()
    
