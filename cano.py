'''
cano.py - classes for canopy simulations

Student Name: Rovindu Tharin 
Student ID  : 22188221

Version History:
    - 9/11/24 - original version released (temp_basecode.zip)
    - 11/9/24 - extended version released for tasks 3 & 4
    - 14/9/24 - added a house class required for the task3 and 4
    - 23/9/24 - added the class of pond
    - 24/9/24 - After a super class is added and all the formats regard to road is initiated
    - 29/9/24 - adjusted the code for 3d array rgb format
    - 29/9/24 - created all for park land blocks
    - 30/9/24 - created all for HouseYard and Forest Blocks
    - 1/10/24 - Changed variables to PascalCase and tried thermal attributes
    - 2/10/24 - Did the thermal simulation for 24 hours
    - 4/10/24 - Fixed the changing tree pos, color and size
    - 5/10/24 - Tested Dark RGB method - didnt worked properly
    - 6/10/24 - Successfully added day night rgb transistions
    - 7/10/24 - Successfully added average temp of one plot
    - 8/10/24 - Successfully added the thermal plot and calculation
    - 8/10/24 - Added user input and exception handling
    - 9/10/24 - Successfully added the thermal analysis report
    - 9/10/24 - Successfully added round trees
    - 9/10/24 - Successfully added csv file reading and error handling for garden plants
    - 11/10/24 - All common classes are combined and the name is changed to cano.py
'''
#Importing libraries and packages
import random
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import skimage
from skimage.draw import disk

#Parent class for items
class Item():                   
    def __init__(self, Pos, EnvTemp):
        self.Pos = Pos
        self.EnvTemp = EnvTemp
        
    def GetRGBImage(self):
        pass
    
    def GetTopLeft(self):
        pass
        
    def RGBCol(self):
        pass
    
    def GetThermalImage(self):
        pass

class House(Item):
    
    def __init__(self, Pos, Height, Width, EnvTemp):
        super().__init__(Pos, EnvTemp)
        self.Height = Height    
        self.Width = Width  
        self.ThermalPropVal = 18    #Thermal property value of the house
        self.ThermalValue = 0       #Thermal value variable that will be passed to the thermal simulation
        self.ColourName = "saddlebrown"
        self.RGBCol = np.asarray(mcolors.to_rgb(self.ColourName))
    
    def GetRGBImage(self):
        h = self.Height
        w = self.Width
        Img = np.ones((h,w,3)) * self.RGBCol #Creation of a rectangle
        return Img
    
    def SetColourName(self, NewColourName):
        self.ColourName = NewColourName
        self.RGBCol = np.asarray(mcolors.to_rgb(self.ColourName))
        return self
        
    def GetThermalImage(self):
        self.ThermalValue = self.EnvTemp + self.ThermalPropVal
        h = self.Height
        w = self.Width
        self.Img = np.ones((h,w)) * self.ThermalValue #Same shape but multiplied with thermal value
        return self.Img
        
    def GetThermalValue(self):
        self.ThermalValue = self.EnvTemp + self.ThermalPropVal
        return self.ThermalValue

    def GetTopLeft(self):
        XLeft = self.Pos[0] - self.Width//2
        YTop = self.Pos[1] - self.Height//2
        return (XLeft,YTop)
        
class MainRoad(House):
    def __init__(self, Pos, Height, Width, EnvTemp):
        super().__init__(Pos, Height, Width, EnvTemp)
        self.ThermalPropVal = 25
        self.ColourName = "gray"
        self.RGBCol = np.asarray(mcolors.to_rgb(self.ColourName))
    
class Pond(House):
    def __init__(self, Pos, Height, Width, EnvTemp):
        super().__init__(Pos, Height, Width, EnvTemp)
        self.ThermalPropVal = 1
        self.ColourName = "lightskyblue"
        self.RGBCol = np.asarray(mcolors.to_rgb(self.ColourName))

class Hut(House):
    def __init__(self, Pos, Height, Width, EnvTemp, RGBColor):
        super().__init__(Pos, Height, Width, EnvTemp)
        self.ThermalPropVal = 15
        self.RGBColor = RGBColor
        self.RGBCol = self.RGBColor

    
class InternalRoad(House):
    def __init__(self, Pos, Height, Width, EnvTemp):
        super().__init__(Pos, Height, Width, EnvTemp)
        self.ThermalPropVal = 20
        self.ColourName = "khaki"
        self.RGBCol = np.asarray(mcolors.to_rgb(self.ColourName))

        
class Pool(House):
    def __init__(self, Pos, Height, Width, EnvTemp):
        super().__init__(Pos, Height, Width, EnvTemp)
        self.ThermalPropVal = 1
        self.ColourName = "skyblue"
        self.RGBCol = np.asarray(mcolors.to_rgb(self.ColourName))


class GardenGround(House):
    def __init__(self, Pos, Height, Width, EnvTemp):
        super().__init__(Pos, Height, Width, EnvTemp)
        self.ThermalPropVal = 10
        self.ColourName = "wheat"
        self.RGBCol = np.asarray(mcolors.to_rgb(self.ColourName))

        
class Grass(House):
    def __init__(self, Pos, Height, Width, EnvTemp):
        super().__init__(Pos, Height, Width, EnvTemp)
        self.ThermalPropVal = 5
        self.ColourName = "mediumseagreen"
        self.RGBCol = np.asarray(mcolors.to_rgb(self.ColourName))
    
class RainDrop():
    def __init__(self, EnvTemp):
        #Random Size
        SizeList = [3,4,6]
        self.Size = random.choice(SizeList)
        
        #Random Colour
        self.C1 = np.asarray(mcolors.to_rgb("royalblue"))
        self.C2 = np.asarray(mcolors.to_rgb("cornflowerblue"))
        self.C3 = np.asarray(mcolors.to_rgb("deepskyblue"))
        RGBColorList = [self.C1, self.C2, self.C3]
        self.RGBColor = random.choice(RGBColorList)
        
        #Limits
        XLim1 = 6
        XLim2 = 95
        YLim1 = 6
        YLim2 = 75
        
        XPos = random.randint(XLim1  , XLim2 ) # limits +- half the largest tree Size so it stays on bound
        YPos = random.randint(YLim1  , YLim2 ) # limits +- half the largest tree Size so it stays on bound 
        self.Pos = [XPos, YPos]
        self.ThermalPropVal = 0.5
        self.ThermalValue = 0
        self.EnvTemp = EnvTemp
        
    def GetRGBImage(self):
        s = self.Size
        Img = np.ones((s,s,3)) * self.RGBColor
        return Img
        
    def GetThermalImage(self):
        self.ThermalValue = self.EnvTemp + self.ThermalPropVal
        s = self.Size
        self.Img = np.ones((s,s)) * self.ThermalValue 
        return self.Img
    
    def GetThermalValue(self):
        self.ThermalValue = self.EnvTemp + self.ThermalPropVal
        return self.ThermalValue

    def GetTopLeft(self):
        XLeft = self.Pos[0] - self.Size//2
        YTop = self.Pos[1] - self.Size//2
        return (XLeft,YTop)
        
class Snow(RainDrop):
    def __init__(self, EnvTemp):
        super().__init__(EnvTemp)
        self.C4 = np.asarray(mcolors.to_rgb("snow"))
        self.C5 = np.asarray(mcolors.to_rgb("white"))
        self.C6 = np.asarray(mcolors.to_rgb("lightgrey"))
        
        RGBColorList = [self.C4, self.C5, self.C6]
        self.RGBColor = random.choice(RGBColorList)
        
class Tree(Item):
        
    def __init__(self, Pos, EnvTemp, Size, RGBCol, Time):
        super().__init__(Pos, EnvTemp)
        self.Size = Size
        self.RGBCol = RGBCol
        self.ThermalPropVal = 10 
        self.ThermalValue = 0
        self.Time = Time

    def GetRGBImage(self):
        s = self.Size
        
        #Matching the background colour of grass to highlight the circle
        if self.Time <= 5 or self.Time >= 19: #Colour change transistion at 5 am and 7 pm
            ColourName ="green"
        elif self.Time == 6 or self.Time == 18: #Colour change transistion at 6 am and 6 pm
            ColourName ="forestgreen"
        else:
            ColourName ="mediumseagreen"
  
        Img = np.ones((s,s,3)) * np.asarray(mcolors.to_rgb(ColourName)) 
        rr, cc = disk((s/2,s/2),s/2) # Used the disk function from skimage to create a circular shape, position and radius is taken as size/2
        
        Img[rr,cc,:] = self.RGBCol #Colour the inside of the circle with the RGB Colour value

        return Img
        
    def GetThermalImage(self):
        self.ThermalValue = self.EnvTemp + self.ThermalPropVal
        s = self.Size
        
        GrassThermalVal = self.EnvTemp + 5  # Grass thermal value so that the outer of the circle is blended
        self.Img = np.ones((s,s)) * GrassThermalVal 
        
        rr, cc = disk((s/2,s/2),s/2) # Used the disk function from skimage to create a circular shape, position and radius is taken as size/2
        
        self.Img[rr,cc] = self.ThermalValue #Colour the inside of the circle with the tree thermal Colour value
        return self.Img
        
    def GetThermalValue(self):
        self.ThermalValue = self.EnvTemp + self.ThermalPropVal
        return self.ThermalValue

    def GetTopLeft(self):
        XLeft = self.Pos[0] - self.Size//2
        YTop = self.Pos[1] - self.Size//2
        return (XLeft,YTop)      
        
class Garden(Item):
        
    def __init__(self, Pos, EnvTemp, PlantName):
        super().__init__(Pos, EnvTemp)
        self.ThermalPropVal = 13
        self.ThermalValue = 0
        self.PlantName = PlantName
        self.Size = 6
        
    def GetRGBImage(self):
        Shape = np.ones((6,6,3)) #Shape of 1 plant
        
        FilePlantName = self.PlantName #Get the file plant name
        CSVData= np.loadtxt(f"CSVFiles/{FilePlantName}", delimiter = ',').astype(float) #Read the CSV 2D shape file
        Img = CSVData.reshape(Shape.shape[0], Shape.shape[1], Shape.shape[2]) #Reshape the 2D to 3D RGB

        return Img
        
    def GetThermalImage(self):
        self.ThermalValue = self.EnvTemp + self.ThermalPropVal
        s = self.Size
        self.Img = np.ones((s,s)) * self.ThermalValue #Same layout used and the thermal value is multiplied
        return self.Img
        
    def GetThermalValue(self):
        self.ThermalValue = self.EnvTemp + self.ThermalPropVal
        return self.ThermalValue

    def GetTopLeft(self):
        XLeft = self.Pos[0] - self.Size//2
        YTop = self.Pos[1] - self.Size//2
        return (XLeft,YTop)    

class Block():

    def __init__(self,TopLeft):       # Size of Block square
        self.TopLeft = TopLeft  # (x,y) coord of TopLeft of Block
        self.ItemsRGB = []         # empty list to hold RGB Items
        self.ItemsThermal = []

    def GetTopLeft(self):
        return self.TopLeft

    def AddItemRGB(self, Item):
        self.ItemsRGB.append(Item)
        
    def AddItemThermal(self, Item):
        self.ItemsThermal.append(Item)

    def GenerateImageRGB(self):
        Grid = np.ones((80,100,3))  # temporary Grid for Block Img of 80 x 100 3D array

        for Item in self.ItemsRGB:
            TopLeft = Item.GetTopLeft() # TopLeft coord of Item within Block
            Img = Item.GetRGBImage()       
            CxStart = TopLeft[0]          # x is columns
            RyStart = TopLeft[1]          # y is rows
            CxStop = CxStart + Img.shape[1]
            RyStop = RyStart + Img.shape[0]
            Grid[RyStart:RyStop,CxStart:CxStop,:] = Img[:,:,:] # overlay Item on Grid
        return Grid
        
    def GenerateImageThermal(self):
    
        Grid = np.ones((80,100))  # temporary Grid for Block Img of 80 x 100 2D array

        for Item in self.ItemsRGB:
            TopLeft = Item.GetTopLeft() # TopLeft coord of Item within Block
            Img = Item.GetThermalImage()       
            CxStart = TopLeft[0]          # x is columns
            RyStart = TopLeft[1]          # y is rows
            CxStop = CxStart + Img.shape[1]
            RyStop = RyStart + Img.shape[0]
            Grid[RyStart:RyStop,CxStart:CxStop] = Img[:,:] # overlay Item on Grid
        return Grid
        
class ParkLand():
    
    def __init__(self, BlockNo, BlockList, EnvTemperature, TreePosX, TreePosY, NoOfTrees, TreeSize, TreeRGB, HutColor, Time):
        self.BlockNo = BlockNo
        self.BlockList = BlockList
        self.Blocks = self.BlockList
        self.EnvTemp = EnvTemperature
        self.TreePosX = TreePosX
        self.TreePosY = TreePosY
        self.NoOfTrees = NoOfTrees
        self.TreeSize = TreeSize
        self.TreeRGB = TreeRGB
        self.HutColor = HutColor
        self.Time = Time
        self.ThermalVal = []
        
        #Attributes of Object Creation data
        self.Grass1 = Grass((50,40), 80, 100, self.EnvTemp)
        self.MainroadTop = MainRoad((50,3), 6, 90, self.EnvTemp)
        self.MainroadBottom = MainRoad((50,77), 6, 90, self.EnvTemp)
        self.MainroadLeft = MainRoad((3,40), 80, 6, self.EnvTemp)
        self.MainroadRight = MainRoad((97,40), 80, 6, self.EnvTemp)
        self.Pond1 = Pond((84,16), 20, 20, self.EnvTemp)
        self.Hut1 = Hut((50,20), 25, 30, self.EnvTemp,self.HutColor[0])
        self.Hut2 = Hut((78,55), 32, 25, self.EnvTemp, self.HutColor[1])
        self.InternalRoad1 = InternalRoad((45,53), 41, 9, self.EnvTemp)
        self.InternalRoad2 = InternalRoad((56,53), 9, 20, self.EnvTemp)
        self.InternalRoad3 = InternalRoad((80,32), 13, 9, self.EnvTemp)
        self.InternalRoad4 = InternalRoad((69,15), 9, 9, self.EnvTemp)
        self.TreeItemsList = []
        for x in range(self.NoOfTrees):  #Loop to create trees in each block
            z = Tree((self.TreePosX[x], self.TreePosY[x]), self.EnvTemp, self.TreeSize[x], self.TreeRGB[x], self.Time)
            self.TreeItemsList.append(z)
        
    def RGBBlock(self):
        
        if self.Time <= 5 or self.Time >= 19: #Colour change transistion at 5 am and 7 pm Darker colour
            self.Grass1.SetColourName("green")
            self.MainroadTop.SetColourName("black")
            self.MainroadBottom.SetColourName("black")
            self.MainroadLeft.SetColourName("black")
            self.MainroadRight.SetColourName("black")
            self.Pond1.SetColourName("deepskyblue")
            self.Hut1.SetColourName("hotpink")
            self.Hut2.SetColourName("mediumorchid")
            self.InternalRoad1.SetColourName("gold")
            self.InternalRoad2.SetColourName("gold")
            self.InternalRoad3.SetColourName("gold")
            self.InternalRoad4.SetColourName("gold")
        elif self.Time == 6 or self.Time == 18: #Colour change transistion at 6 am and 6 pm Less darker colour
            self.Grass1.SetColourName("forestgreen")
            self.MainroadTop.SetColourName("dimgray")
            self.MainroadBottom.SetColourName("dimgray")
            self.MainroadLeft.SetColourName("dimgray")
            self.MainroadRight.SetColourName("dimgray")
            self.Pond1.SetColourName("darkturquoise")
            self.Hut1.SetColourName("palevioletred")
            self.Hut2.SetColourName("violet")
            self.InternalRoad1.SetColourName("darkkhaki")
            self.InternalRoad2.SetColourName("darkkhaki")
            self.InternalRoad3.SetColourName("darkkhaki")
            self.InternalRoad4.SetColourName("darkkhaki")
        
        #Adding objects
        #Grass
        self.Blocks[self.BlockNo].AddItemRGB(self.Grass1)
        
        self.Blocks[self.BlockNo].AddItemRGB(self.MainroadTop)  #top main road
        self.Blocks[self.BlockNo].AddItemRGB(self.MainroadBottom)  #bottom main road
        self.Blocks[self.BlockNo].AddItemRGB(self.MainroadLeft)  #left main road
        self.Blocks[self.BlockNo].AddItemRGB(self.MainroadRight) # right main road
        #Pond
        self.Blocks[self.BlockNo].AddItemRGB(self.Pond1)
        #Hut
        self.Blocks[self.BlockNo].AddItemRGB(self.Hut1)
        self.Blocks[self.BlockNo].AddItemRGB(self.Hut2)
        #Internal Roads
        self.Blocks[self.BlockNo].AddItemRGB(self.InternalRoad1)
        self.Blocks[self.BlockNo].AddItemRGB(self.InternalRoad2)
        self.Blocks[self.BlockNo].AddItemRGB(self.InternalRoad3)
        self.Blocks[self.BlockNo].AddItemRGB(self.InternalRoad4)
        
        for x in range(self.NoOfTrees):  #Loop to create trees in each block
            self.Blocks[self.BlockNo].AddItemRGB(self.TreeItemsList[x]) 
    
    
            
    def ThermalBlock(self):
        #Grass
        self.Blocks[self.BlockNo].AddItemThermal(self.Grass1)
        #Main road frame
        self.Blocks[self.BlockNo].AddItemThermal(self.MainroadTop)  #top main road
        self.Blocks[self.BlockNo].AddItemThermal(self.MainroadBottom)  #bottom main road
        self.Blocks[self.BlockNo].AddItemThermal(self.MainroadLeft)  #left main road
        self.Blocks[self.BlockNo].AddItemThermal(self.MainroadRight) # right main road
        #Pond
        self.Blocks[self.BlockNo].AddItemThermal(self.Pond1)
        #Hut
        self.Blocks[self.BlockNo].AddItemThermal(self.Hut1)
        self.Blocks[self.BlockNo].AddItemThermal(self.Hut2)
        #Internal Roads
        self.Blocks[self.BlockNo].AddItemThermal(self.InternalRoad1)
        self.Blocks[self.BlockNo].AddItemThermal(self.InternalRoad2)
        self.Blocks[self.BlockNo].AddItemThermal(self.InternalRoad3)
        self.Blocks[self.BlockNo].AddItemThermal(self.InternalRoad4)
        
        for x in range(self.NoOfTrees):  #Loop to create trees in each block
            self.Blocks[self.BlockNo].AddItemThermal(self.TreeItemsList[x])
            
            
    def GetAverageThermal(self):
        #Getting Thermal Values of each item
        T1 = self.Grass1.GetThermalValue()
        T2 = self.MainroadTop.GetThermalValue()
        T3 = self.MainroadBottom.GetThermalValue()
        T4 = self.MainroadLeft.GetThermalValue()
        T5 = self.MainroadRight.GetThermalValue()
        T6 = self.Pond1.GetThermalValue()
        T7 = self.Hut1.GetThermalValue()
        T8 = self.Hut2.GetThermalValue()
        T9 = self.InternalRoad1.GetThermalValue()
        T10 = self.InternalRoad2.GetThermalValue()
        T11 = self.InternalRoad3.GetThermalValue()
        T12 = self.InternalRoad4.GetThermalValue()
        
        #Thermal Value List
        self.ThermalVal = [T1, T2, T3, T4, T5, T6, T7, T8, T9, T10, T11, T12]
        #Store Thermal Values of trees
        for x in range(self.NoOfTrees):
            T = self.TreeItemsList[x].GetThermalValue()
            self.ThermalVal.append(T)
        
        AvgTempVal = sum(self.ThermalVal)/len(self.ThermalVal) #Finding Average
        return AvgTempVal

class HouseYard():
    
    def __init__(self, BlockNo, BlockList, EnvTemperature, TreePosX, TreePosY, NoOfTrees, TreeSize, TreeRGB, Time, PlantFileName):
        self.BlockNo = BlockNo
        self.BlockList = BlockList
        self.Blocks = self.BlockList
        self.EnvTemp = EnvTemperature
        self.TreePosX = TreePosX
        self.TreePosY = TreePosY
        self.NoOfTrees = NoOfTrees
        self.TreeSize = TreeSize
        self.TreeRGB = TreeRGB
        self.Time = Time
        self.PlantFileName = PlantFileName
        self.ThermalVal = []
        
        #Attributes of Object creation
        self.Grass1 = Grass((50,40), 80, 100, self.EnvTemp)
        self.MainroadTop = MainRoad((50,3), 6, 90, self.EnvTemp)
        self.MainroadBottom = MainRoad((50,77), 6, 90, self.EnvTemp)
        self.MainroadLeft = MainRoad((3,40), 80, 6, self.EnvTemp)
        self.MainroadRight = MainRoad((97,40), 80, 6, self.EnvTemp)
        self.House1 = House((32,33), 30, 45, self.EnvTemp)
        self.InternalRoad1 = InternalRoad((25,12), 12, 9, self.EnvTemp)
        self.Pool1 = Pool((75,30), 38, 28, self.EnvTemp)
        self.GardenGround1 = GardenGround((33,61), 20, 45, self.EnvTemp)
        self.TreeItemsList = []
        for x in range(self.NoOfTrees):  #Loop to create trees in each block
            z = Tree((self.TreePosX[x], self.TreePosY[x]), self.EnvTemp, self.TreeSize[x], self.TreeRGB[x], self.Time)
            self.TreeItemsList.append(z)
        
        self.GardenItemsList = []     
        for y in range(2): # 2 rows of the inner loop
            for x in range(5): # 5 trees in 5 coloumns
                z = Garden((17 + (x*8), 57 + (y*8)), self.EnvTemp, self.PlantFileName) 
                self.GardenItemsList.append(z)
        
                
    def RGBBlock(self):

        if self.Time <= 5 or self.Time >= 19: #Colour change transistion at 5 am and 7 pm
            self.Grass1.SetColourName("green")
            self.MainroadTop.SetColourName("black")
            self.MainroadBottom.SetColourName("black")
            self.MainroadLeft.SetColourName("black")
            self.MainroadRight.SetColourName("black")
            self.House1.SetColourName("maroon")
            self.InternalRoad1.SetColourName("gold")
            self.Pool1.SetColourName("dodgerblue")
            self.GardenGround1.SetColourName("burlywood")
    
        elif self.Time == 6 or self.Time == 18: #Colour change transistion at 6 am and 6 pm
            self.Grass1.SetColourName("forestgreen")
            self.MainroadTop.SetColourName("dimgray")
            self.MainroadBottom.SetColourName("dimgray")
            self.MainroadLeft.SetColourName("dimgray")
            self.MainroadRight.SetColourName("dimgray")
            self.House1.SetColourName("darkred")
            self.InternalRoad1.SetColourName("darkkhaki")
            self.Pool1.SetColourName("lightskyblue")
            self.GardenGround1.SetColourName("navajowhite")
        
        #Grass
        self.Blocks[self.BlockNo].AddItemRGB(self.Grass1)
        #Main road frame
        self.Blocks[self.BlockNo].AddItemRGB(self.MainroadTop)  #top main road
        self.Blocks[self.BlockNo].AddItemRGB(self.MainroadBottom)  #bottom main road
        self.Blocks[self.BlockNo].AddItemRGB(self.MainroadLeft)  #left main road
        self.Blocks[self.BlockNo].AddItemRGB(self.MainroadRight) # right main road
        #House
        self.Blocks[self.BlockNo].AddItemRGB(self.House1)
        #Internal Road
        self.Blocks[self.BlockNo].AddItemRGB(self.InternalRoad1)
        #Pool
        self.Blocks[self.BlockNo].AddItemRGB(self.Pool1)
        #Garden
        self.Blocks[self.BlockNo].AddItemRGB(self.GardenGround1)
        #Creation of the garden trees
        for x in range(10): 
            self.Blocks[self.BlockNo].AddItemRGB(self.GardenItemsList[x]) #Iterate in each created object
        
        #Tree Creation
        for x in range(self.NoOfTrees): 
            self.Blocks[self.BlockNo].AddItemRGB(self.TreeItemsList[x]) 
            
    def ThermalBlock(self):
        #Grass
        self.Blocks[self.BlockNo].AddItemThermal(self.Grass1)
        #Main road frame
        self.Blocks[self.BlockNo].AddItemThermal(self.MainroadTop)  #top main road
        self.Blocks[self.BlockNo].AddItemThermal(self.MainroadBottom)  #bottom main road
        self.Blocks[self.BlockNo].AddItemThermal(self.MainroadLeft)  #left main road
        self.Blocks[self.BlockNo].AddItemThermal(self.MainroadRight) # right main road
        
        #House
        self.Blocks[self.BlockNo].AddItemThermal(self.House1)
        #Internal Road
        self.Blocks[self.BlockNo].AddItemThermal(self.InternalRoad1)
        #Pool
        self.Blocks[self.BlockNo].AddItemThermal(self.Pool1)
        #Garden
        self.Blocks[self.BlockNo].AddItemThermal(self.GardenGround1)
        #Creation of the garden trees
        for x in range(10): 
            self.Blocks[self.BlockNo].AddItemThermal(self.GardenItemsList[x])
        
        #Tree Creation
        for x in range(self.NoOfTrees): 
            self.Blocks[self.BlockNo].AddItemThermal(self.TreeItemsList[x])
            
    def GetAverageThermal(self):
        T1 = self.Grass1.GetThermalValue()
        T2 = self.MainroadTop.GetThermalValue()
        T3 = self.MainroadBottom.GetThermalValue()
        T4 = self.MainroadLeft.GetThermalValue()
        T5 = self.MainroadRight.GetThermalValue()
        T6 = self.House1.GetThermalValue()
        T7 = self.InternalRoad1.GetThermalValue()
        T8 = self.Pool1.GetThermalValue()
        T9 = self.GardenGround1.GetThermalValue()

        self.ThermalVal = [T1, T2, T3, T4, T5, T6, T7, T8, T9]
        
        #Append thermal Values of Trees
        for x in range(self.NoOfTrees):
            T = self.TreeItemsList[x].GetThermalValue()
            self.ThermalVal.append(T)
        
        #Append thermal values of garden plants
        for x in range(10):
            T = self.GardenItemsList[x].GetThermalValue()
            self.ThermalVal.append(T)
        
        AvgTempVal = sum(self.ThermalVal)/len(self.ThermalVal)
        return AvgTempVal
            
class Forest():
    
    def __init__(self, BlockNo, BlockList, EnvTemperature, TreePosX, TreePosY, NoOfTrees, TreeSize, TreeRGB, Time):
        self.BlockNo = BlockNo
        self.BlockList = BlockList
        self.Blocks = self.BlockList
        self.EnvTemp = EnvTemperature
        self.TreePosX = TreePosX
        self.TreePosY = TreePosY
        self.NoOfTrees = NoOfTrees
        self.TreeSize = TreeSize
        self.TreeRGB = TreeRGB
        self.Time = Time
        self.ThermalVal = []
        
        #Attributes of Object creation
        self.Grass1 = Grass((50,40), 80, 100, self.EnvTemp)
        self.MainroadTop = MainRoad((50,3), 6, 90, self.EnvTemp)
        self.MainroadBottom = MainRoad((50,77), 6, 90, self.EnvTemp)
        self.MainroadLeft = MainRoad((3,40), 80, 6, self.EnvTemp)
        self.MainroadRight = MainRoad((97,40), 80, 6, self.EnvTemp)
        self.TreeItemsList = []
        for x in range(self.NoOfTrees):  #Loop to create trees in each block
            z = Tree((self.TreePosX[x], self.TreePosY[x]), self.EnvTemp, self.TreeSize[x], self.TreeRGB[x], self.Time)
            self.TreeItemsList.append(z)
        
    def RGBBlock(self):

        if self.Time <= 5 or self.Time >= 19: #Colour change transistion at 5 am and 7 pm
            self.Grass1.SetColourName("green")
            self.MainroadTop.SetColourName("black")
            self.MainroadBottom.SetColourName("black")
            self.MainroadLeft.SetColourName("black")
            self.MainroadRight.SetColourName("black")
    
        elif self.Time == 6 or self.Time == 18: #Colour change transistion at 6 am and 6 pm
            self.Grass1.SetColourName("forestgreen")
            self.MainroadTop.SetColourName("dimgray")
            self.MainroadBottom.SetColourName("dimgray")
            self.MainroadLeft.SetColourName("dimgray")
            self.MainroadRight.SetColourName("dimgray")
        
        #Grass
        self.Blocks[self.BlockNo].AddItemRGB(self.Grass1)
        #Main road frame
        self.Blocks[self.BlockNo].AddItemRGB(self.MainroadTop)  #top main road
        self.Blocks[self.BlockNo].AddItemRGB(self.MainroadBottom)  #bottom main road
        self.Blocks[self.BlockNo].AddItemRGB(self.MainroadLeft)  #left main road
        self.Blocks[self.BlockNo].AddItemRGB(self.MainroadRight) # right main road
                
        #Adding trees  
        for x in range(self.NoOfTrees):  #Inner loop to create 7 trees in each block
            self.Blocks[self.BlockNo].AddItemRGB(self.TreeItemsList[x]) #Random locations
            
    def ThermalBlock(self):
        #Grass
        self.Blocks[self.BlockNo].AddItemThermal(self.Grass1)
        
        #Main road frame
        self.Blocks[self.BlockNo].AddItemThermal(self.MainroadTop)  #top main road
        self.Blocks[self.BlockNo].AddItemThermal(self.MainroadBottom)  #bottom main road
        self.Blocks[self.BlockNo].AddItemThermal(self.MainroadLeft)  #left main road
        self.Blocks[self.BlockNo].AddItemThermal(self.MainroadRight) # right main road
                
        for x in range(self.NoOfTrees):  #Loop to create trees in each block
            self.Blocks[self.BlockNo].AddItemThermal(self.TreeItemsList[x]) #Random locations
            
    def GetAverageThermal(self):
        T1 = self.Grass1.GetThermalValue()
        T2 = self.MainroadTop.GetThermalValue()
        T3 = self.MainroadBottom.GetThermalValue()
        T4 = self.MainroadLeft.GetThermalValue()
        T5 = self.MainroadRight.GetThermalValue()

        self.ThermalVal = [T1, T2, T3, T4, T5]
        
        #Append thermal values of trees
        for x in range(self.NoOfTrees):
            T = self.TreeItemsList[x].GetThermalValue()
            self.ThermalVal.append(T)
     
        AvgTempVal = sum(self.ThermalVal)/len(self.ThermalVal)
        return AvgTempVal
        
class ParkLandRain(ParkLand):

    def __init__(self, BlockNo, BlockList, EnvTemperature, TreePosX, TreePosY, NoOfTrees, TreeSize, TreeRGB, HutColor, Time, NoOfRainDrops):
        super().__init__(BlockNo, BlockList, EnvTemperature, TreePosX, TreePosY, NoOfTrees, TreeSize, TreeRGB, HutColor, Time)
        self.NoOfRainDrops = NoOfRainDrops
        
        #Attributes of Object Creation data
        self.RainDropItemsList = []
        for x in range(self.NoOfRainDrops):  #Loop to create RainDrops in each block
            z = RainDrop(self.EnvTemp)
            self.RainDropItemsList.append(z)
            
    def RGBBlock(self):
        super().RGBBlock()
        for x in range(self.NoOfRainDrops):  #Loop to create RainDrops in each block
            self.Blocks[self.BlockNo].AddItemRGB(self.RainDropItemsList[x]) 
    
    def ThermalBlock(self):
        super().ThermalBlock()
        for x in range(self.NoOfRainDrops):  #Loop to create RainDrops in each block
            self.Blocks[self.BlockNo].AddItemThermal(self.RainDropItemsList[x]) 
            
    def GetAverageThermal(self):
        super().GetAverageThermal()
        for x in range(self.NoOfRainDrops):
            Y = self.RainDropItemsList[x].GetThermalValue()
            self.ThermalVal.append(Y)
            
        AvgTempVal = sum(self.ThermalVal)/len(self.ThermalVal) #Finding Average
        return AvgTempVal
            
class HouseYardRain(HouseYard):

    def __init__(self, BlockNo, BlockList, EnvTemperature, TreePosX, TreePosY, NoOfTrees, TreeSize, TreeRGB, Time, PlantFileName, NoOfRainDrops):
        super().__init__(BlockNo, BlockList, EnvTemperature, TreePosX, TreePosY, NoOfTrees, TreeSize, TreeRGB, Time, PlantFileName)
        self.NoOfRainDrops = NoOfRainDrops
        
        #Attributes of Object Creation data
        self.RainDropItemsList = []
        for x in range(self.NoOfRainDrops):  #Loop to create RainDrops in each block
            z = RainDrop(self.EnvTemp)
            self.RainDropItemsList.append(z)
        
    def RGBBlock(self):
        super().RGBBlock()
        for x in range(self.NoOfRainDrops):  #Loop to create RainDrops in each block
            self.Blocks[self.BlockNo].AddItemRGB(self.RainDropItemsList[x]) 
    
    def ThermalBlock(self):
        super().ThermalBlock()
        for x in range(self.NoOfRainDrops):  #Loop to create RainDrops in each block
            self.Blocks[self.BlockNo].AddItemThermal(self.RainDropItemsList[x]) 
            
    def GetAverageThermal(self):
        super().GetAverageThermal()
        for x in range(self.NoOfRainDrops):
            Y = self.RainDropItemsList[x].GetThermalValue()
            self.ThermalVal.append(Y)
        AvgTempVal = sum(self.ThermalVal)/len(self.ThermalVal) #Finding Average
        return AvgTempVal
       
class ForestRain(Forest):

    def __init__(self, BlockNo, BlockList, EnvTemperature, TreePosX, TreePosY, NoOfTrees, TreeSize, TreeRGB, Time, NoOfRainDrops):
        super().__init__(BlockNo, BlockList, EnvTemperature, TreePosX, TreePosY, NoOfTrees, TreeSize, TreeRGB, Time)
        self.NoOfRainDrops = NoOfRainDrops
        
        #Attributes of Object Creation data
        self.RainDropItemsList = []
        for x in range(self.NoOfRainDrops):  #Loop to create RainDrops in each block
            z = RainDrop(self.EnvTemp)
            self.RainDropItemsList.append(z)
            
    def RGBBlock(self):
        super().RGBBlock()
        for x in range(self.NoOfRainDrops):  #Loop to create RainDrops in each block
            self.Blocks[self.BlockNo].AddItemRGB(self.RainDropItemsList[x]) 
    
    def ThermalBlock(self):
        super().ThermalBlock()
        for x in range(self.NoOfRainDrops):  #Loop to create RainDrops in each block
            self.Blocks[self.BlockNo].AddItemThermal(self.RainDropItemsList[x]) 
            
    def GetAverageThermal(self):
        super().GetAverageThermal()
        for x in range(self.NoOfRainDrops):
            Y = self.RainDropItemsList[x].GetThermalValue()
            self.ThermalVal.append(Y)
            
        AvgTempVal = sum(self.ThermalVal)/len(self.ThermalVal) #Finding Average
        return AvgTempVal
        
class ParkLandSnow(ParkLand):

    def __init__(self, BlockNo, BlockList, EnvTemperature, TreePosX, TreePosY, NoOfTrees, TreeSize, TreeRGB, HutColor, Time, NoOfSnow):
        super().__init__(BlockNo, BlockList, EnvTemperature, TreePosX, TreePosY, NoOfTrees, TreeSize, TreeRGB, HutColor, Time)
        self.NoOfSnow = NoOfSnow
        
        #Attributes of Object Creation data
        self.SnowItemsList = []
        for x in range(self.NoOfSnow):  #Loop to create Snow in each block
            z = Snow(self.EnvTemp)
            self.SnowItemsList.append(z)
            
            
    def RGBBlock(self):
        super().RGBBlock()
        
        if self.Time <= 5 or self.Time >= 19: #Colour change transistion at 5 am and 7 pm Darker colour
            self.Pond1.SetColourName("powderblue")
    
        elif self.Time == 6 or self.Time == 18: #Colour change transistion at 6 am and 6 pm Less darker colour
            self.Pond1.SetColourName("lightcyan")
            
        for x in range(self.NoOfSnow):  #Loop to create Snow in each block
            self.Blocks[self.BlockNo].AddItemRGB(self.SnowItemsList[x]) 
    
    def ThermalBlock(self):
        super().ThermalBlock()
        for x in range(self.NoOfSnow):  #Loop to create Snow in each block
            self.Blocks[self.BlockNo].AddItemThermal(self.SnowItemsList[x]) 
            
    def GetAverageThermal(self):
        super().GetAverageThermal()
        for x in range(self.NoOfSnow):
            Y = self.SnowItemsList[x].GetThermalValue()
            self.ThermalVal.append(Y)
            
        AvgTempVal = sum(self.ThermalVal)/len(self.ThermalVal) #Finding Average
        return AvgTempVal
        
class HouseYardSnow(HouseYard):

    def __init__(self, BlockNo, BlockList, EnvTemperature, TreePosX, TreePosY, NoOfTrees, TreeSize, TreeRGB, Time, PlantFileName, NoOfSnow):
        super().__init__(BlockNo, BlockList, EnvTemperature, TreePosX, TreePosY, NoOfTrees, TreeSize, TreeRGB, Time, PlantFileName)
        self.NoOfSnow = NoOfSnow
        
        #Attributes of Object Creation data
        self.SnowItemsList = []
        for x in range(self.NoOfSnow):  #Loop to create Snow in each block
            z = Snow(self.EnvTemp)
            self.SnowItemsList.append(z)
        
    def RGBBlock(self):
        super().RGBBlock()
        
        if self.Time <= 5 or self.Time >= 19: #Colour change transistion at 5 am and 7 pm
            self.House1.SetColourName("sandybrown")
            self.Pool1.SetColourName("powderblue")
    
        elif self.Time == 6 or self.Time == 18: #Colour change transistion at 6 am and 6 pm
            self.House1.SetColourName("peachpuff")
            self.Pool1.SetColourName("lightcyan")
        
        for x in range(self.NoOfSnow):  #Loop to create Snow in each block
            self.Blocks[self.BlockNo].AddItemRGB(self.SnowItemsList[x]) 
    
    def ThermalBlock(self):
        super().ThermalBlock()
        for x in range(self.NoOfSnow):  #Loop to create Snow in each block
            self.Blocks[self.BlockNo].AddItemThermal(self.SnowItemsList[x])  
            
    def GetAverageThermal(self):
        super().GetAverageThermal()
        #Thermal values of Snow
        for x in range(self.NoOfSnow):
            Y = self.SnowItemsList[x].GetThermalValue()
            self.ThermalVal.append(Y)
        AvgTempVal = sum(self.ThermalVal)/len(self.ThermalVal) #Finding Average
        return AvgTempVal
        
class ForestSnow(Forest):

    def __init__(self, BlockNo, BlockList, EnvTemperature, TreePosX, TreePosY, NoOfTrees, TreeSize, TreeRGB, Time, NoOfSnow):
        super().__init__(BlockNo, BlockList, EnvTemperature, TreePosX, TreePosY, NoOfTrees, TreeSize, TreeRGB, Time)
        self.NoOfSnow = NoOfSnow
        
        #Attributes of Object Creation data
        self.SnowItemsList = []
        for x in range(self.NoOfSnow):  #Loop to create Snow in each block
            z = Snow(self.EnvTemp)
            self.SnowItemsList.append(z)
            
    def RGBBlock(self):
        super().RGBBlock()
        for x in range(self.NoOfSnow):  #Loop to create Snow in each block
            self.Blocks[self.BlockNo].AddItemRGB(self.SnowItemsList[x]) 
    
    def ThermalBlock(self):
        super().ThermalBlock()
        for x in range(self.NoOfSnow):  #Loop to create Snow in each block
            self.Blocks[self.BlockNo].AddItemThermal(self.SnowItemsList[x]) 
            
    def GetAverageThermal(self):
        super().GetAverageThermal()
        #Thermal values of Snow
        for x in range(self.NoOfSnow):
            Y = self.SnowItemsList[x].GetThermalValue()
            self.ThermalVal.append(Y)
            
        AvgTempVal = sum(self.ThermalVal)/len(self.ThermalVal) #Finding Average
        return AvgTempVal
