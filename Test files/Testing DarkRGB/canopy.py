'''
canopy.py - module of files for canopy simulations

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
'''
import random
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors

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
        self.EnvTemp = EnvTemp
        self.ThermalPropVal = 18
    
    def RGBCol(self):
        RGBBrown = np.asarray(mcolors.to_rgb("saddlebrown"))
        self.Colour = RGBBrown
        return self.Colour
        
    def DarkRGBCol(self):
        RGBBrown = np.asarray(mcolors.to_rgb("darkred"))
        self.Colour = RGBBrown
        return self.Colour
        
    def GetDarkRGBImage(self):
        h = self.Height
        w = self.Width
        #print(s)
        Img = np.ones((h,w,3)) * self.DarkRGBCol() #row_y/col_x
        return Img
    
    def GetRGBImage(self):
        h = self.Height
        w = self.Width
        #print(s)
        Img = np.ones((h,w,3)) * self.RGBCol() #row_y/col_x
        return Img
        
    def GetThermalImage(self):
        ThermalValue = self.EnvTemp + self.ThermalPropVal
        h = self.Height
        w = self.Width
        self.Img = np.ones((h,w)) * ThermalValue
        return self.Img

    def GetTopLeft(self):
        XLeft = self.Pos[0] - self.Width//2
        YTop = self.Pos[1] - self.Height//2
        return (XLeft,YTop)
        
class MainRoad(House):
    def __init__(self, Pos, Height, Width, EnvTemp):
        super().__init__(Pos, Height, Width, EnvTemp)
        self.ThermalPropVal = 30
        
    def RGBCol(self):
        RGBGray = np.asarray(mcolors.to_rgb("gray"))
        self.Colour = RGBGray
        return self.Colour
    
    def DarkRGBCol(self):
        RGBBrown = np.asarray(mcolors.to_rgb("dimgray"))
        self.Colour = RGBBrown
        return self.Colour
        
    
class Pond(House):
    def __init__(self, Pos, Height, Width, EnvTemp):
        super().__init__(Pos, Height, Width, EnvTemp)
        self.ThermalPropVal = 4
        
    def RGBCol(self):
        RGBLightSkyBlue = np.asarray(mcolors.to_rgb("lightskyblue"))
        self.Colour = RGBLightSkyBlue
        return self.Colour
        
    def DarkRGBCol(self):
        RGBBrown = np.asarray(mcolors.to_rgb("deepskyblue"))
        self.Colour = RGBBrown
        return self.Colour
    

class Hut(House):
    def __init__(self, Pos, Height, Width, EnvTemp,RGBColor):
        super().__init__(Pos, Height, Width, EnvTemp)
        self.ThermalPropVal = 15
        self.RGBColor = RGBColor
        
    def RGBCol(self):
        return self.RGBColor

    
class InternalRoad(House):
    def __init__(self, Pos, Height, Width, EnvTemp):
        super().__init__(Pos, Height, Width, EnvTemp)
        self.ThermalPropVal = 25
        
    def RGBCol(self):
        RGBKhaki = np.asarray(mcolors.to_rgb("khaki"))
        self.Colour = RGBKhaki
        return self.Colour
        
    def DarkRGBCol(self):
        RGBBrown = np.asarray(mcolors.to_rgb("goldenrod"))
        self.Colour = RGBBrown
        return self.Colour

        
class Pool(House):
    def __init__(self, Pos, Height, Width, EnvTemp):
        super().__init__(Pos, Height, Width, EnvTemp)
        self.ThermalPropVal = 4
        
    def RGBCol(self):
        RGBSkyblue = np.asarray(mcolors.to_rgb("skyblue"))
        self.Colour = RGBSkyblue
        return self.Colour
        
    def DarkRGBCol(self):
        RGBBrown = np.asarray(mcolors.to_rgb("deepskyblue"))
        self.Colour = RGBBrown
        return self.Colour


class GardenGround(House):
    def __init__(self, Pos, Height, Width, EnvTemp):
        super().__init__(Pos, Height, Width, EnvTemp)
        self.ThermalPropVal = 10
        
    def RGBCol(self):
        RGBWheat = np.asarray(mcolors.to_rgb("wheat"))
        self.Colour = RGBWheat
        return self.Colour
        
    def DarkRGBCol(self):
        RGBBrown = np.asarray(mcolors.to_rgb("tan"))
        self.Colour = RGBBrown
        return self.Colour

        
class Grass(House):
    def __init__(self, Pos, Height, Width, EnvTemp):
        super().__init__(Pos, Height, Width, EnvTemp)
        self.ThermalPropVal = 2
        
    def RGBCol(self):
        RGBmediumseagreen = np.asarray(mcolors.to_rgb("mediumseagreen"))
        self.Colour = RGBmediumseagreen
        return self.Colour
        
    def DarkRGBCol(self):
        RGBBrown = np.asarray(mcolors.to_rgb("forestgreen"))
        self.Colour = RGBBrown
        return self.Colour

        
class Tree(Item):
        
    def __init__(self, Pos, EnvTemp, Size, RGBCol):
        super().__init__(Pos, EnvTemp)
        self.Size = Size
        self.RGBCol = RGBCol
        self.ThermalPropVal = 10 

    def GetRGBImage(self):
        s = self.Size
        Img = np.ones((s,s,3)) * self.RGBCol
        return Img
        
    def GetThermalImage(self):
        self.ThermalVal = self.EnvTemp + self.ThermalPropVal
        s = self.Size
        self.Img = np.ones((s,s)) * self.ThermalVal
        return self.Img
    
    def GetTopLeft(self):
        XLeft = self.Pos[0] - self.Size//2
        YTop = self.Pos[1] - self.Size//2
        return (XLeft,YTop)      
        
class Garden(Tree):
        
    def __init__(self, Pos, EnvTemp, Size, RGBCol):
        super().__init__(Pos, EnvTemp, Size, RGBCol)
        self.Size = 6
        self.ThermalPropVal = 10
        
    def RGBCol(self):
        C1 = np.asarray(mcolors.to_rgb("forestgreen"))
        self.Colour = C1
        return self.Colour

class Block():

    def __init__(self,TopLeft):       # Size of Block square
        self.TopLeft = TopLeft  # (x,y) coord of TopLeft of Block
        self.ItemsRGB = []         # empty list to hold RGB Items
        self.ItemsDarkRGB = []
        self.ItemsThermal = []     # empty list to hold Thermal Values

    def GetTopLeft(self):
        return self.TopLeft

    def AddItemRGB(self, Item):
        self.ItemsRGB.append(Item)
        
    def AddItemDarkRGB(self, Item):
        self.ItemsDarkRGB.append(Item)
        
    def AddItemThermal(self, Item):
        self.ItemsThermal.append(Item)

    def GenerateImageRGB(self):
        Grid = np.ones((80,100,3))  # temporary Grid for Block Img of 80 x 100

        for Item in self.ItemsRGB:
            TopLeft = Item.GetTopLeft() # TopLeft coord of Item within Block
            Img = Item.GetRGBImage()       
            CxStart = TopLeft[0]          # x is columns
            RyStart = TopLeft[1]          # y is rows
            CxStop = CxStart + Img.shape[1]
            RyStop = RyStart + Img.shape[0]
            Grid[RyStart:RyStop,CxStart:CxStop,:] = Img[:,:,:] # overlay Item on Grid
        return Grid
        
    def GenerateImageDarkRGB(self):
        Grid = np.ones((80,100,3))  # temporary Grid for Block Img of 80 x 100

        for Item in self.ItemsDarkRGB:
            TopLeft = Item.GetTopLeft() # TopLeft coord of Item within Block
            Img = Item.GetDarkRGBImage()       
            CxStart = TopLeft[0]          # x is columns
            RyStart = TopLeft[1]          # y is rows
            CxStop = CxStart + Img.shape[1]
            RyStop = RyStart + Img.shape[0]
            Grid[RyStart:RyStop,CxStart:CxStop,:] = Img[:,:,:] # overlay Item on Grid
        return Grid
        
    def GenerateImageThermal(self):
    
        Grid = np.ones((80,100))  # temporary Grid for Block Img of 80 x 100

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
    
    def __init__(self, BlockNo, BlockList, EnvTemperature, TreePosX, TreePosY, NoOfTrees, TreeSize, TreeRGB, HutColor):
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
        
    def RGBBlock(self):
        #Main road frame
        self.Blocks[self.BlockNo].AddItemRGB(Grass((50,40), 80, 100, self.EnvTemp))
        
        self.Blocks[self.BlockNo].AddItemRGB(MainRoad((50,3), 6, 90, self.EnvTemp))  #top main road
        self.Blocks[self.BlockNo].AddItemRGB(MainRoad((50,77), 6, 90, self.EnvTemp))  #bottom main road
        self.Blocks[self.BlockNo].AddItemRGB(MainRoad((3,40), 80, 6, self.EnvTemp))  #left main road
        self.Blocks[self.BlockNo].AddItemRGB(MainRoad((97,40), 80, 6, self.EnvTemp)) # right main road
        #Pond
        self.Blocks[self.BlockNo].AddItemRGB(Pond((84,16), 20, 20, self.EnvTemp))
        #Hut
        self.Blocks[self.BlockNo].AddItemRGB(Hut((50,20), 25, 30, self.EnvTemp,self.HutColor[0]))
        self.Blocks[self.BlockNo].AddItemRGB(Hut((78,55), 32, 25, self.EnvTemp, self.HutColor[1]))
        #Internal Roads
        self.Blocks[self.BlockNo].AddItemRGB(InternalRoad((45,53), 41, 9, self.EnvTemp))
        self.Blocks[self.BlockNo].AddItemRGB(InternalRoad((56,53), 9, 20, self.EnvTemp))
        self.Blocks[self.BlockNo].AddItemRGB(InternalRoad((80,32), 13, 9, self.EnvTemp))
        self.Blocks[self.BlockNo].AddItemRGB(InternalRoad((69,15), 9, 9, self.EnvTemp))
        
        for x in range(self.NoOfTrees):  #Inner loop to create 7 trees in each block
            self.Blocks[self.BlockNo].AddItemRGB(Tree((self.TreePosX[x], self.TreePosY[x]), self.EnvTemp, self.TreeSize[x], self.TreeRGB[x])) #Random locations
            
    def DarkRGBBlock(self):
        #Main road frame
        self.Blocks[self.BlockNo].AddItemDarkRGB(Grass((50,40), 80, 100, self.EnvTemp))
        
        self.Blocks[self.BlockNo].AddItemDarkRGB(MainRoad((50,3), 6, 90, self.EnvTemp))  #top main road
        self.Blocks[self.BlockNo].AddItemDarkRGB(MainRoad((50,77), 6, 90, self.EnvTemp))  #bottom main road
        self.Blocks[self.BlockNo].AddItemDarkRGB(MainRoad((3,40), 80, 6, self.EnvTemp))  #left main road
        self.Blocks[self.BlockNo].AddItemDarkRGB(MainRoad((97,40), 80, 6, self.EnvTemp)) # right main road
        #Pond
        self.Blocks[self.BlockNo].AddItemDarkRGB(Pond((84,16), 20, 20, self.EnvTemp))
        #Hut
        self.Blocks[self.BlockNo].AddItemDarkRGB(Hut((50,20), 25, 30, self.EnvTemp,self.HutColor[0]))
        self.Blocks[self.BlockNo].AddItemDarkRGB(Hut((78,55), 32, 25, self.EnvTemp, self.HutColor[1]))
        #Internal Roads
        self.Blocks[self.BlockNo].AddItemDarkRGB(InternalRoad((45,53), 41, 9, self.EnvTemp))
        self.Blocks[self.BlockNo].AddItemDarkRGB(InternalRoad((56,53), 9, 20, self.EnvTemp))
        self.Blocks[self.BlockNo].AddItemDarkRGB(InternalRoad((80,32), 13, 9, self.EnvTemp))
        self.Blocks[self.BlockNo].AddItemDarkRGB(InternalRoad((69,15), 9, 9, self.EnvTemp))
        
        #for x in range(self.NoOfTrees):  #Inner loop to create 7 trees in each block
            #self.Blocks[self.BlockNo].AddItemRGB(Tree((self.TreePosX[x], self.TreePosY[x]), self.EnvTemp, self.TreeSize[x], self.TreeRGB[x])) #Random locations
            
            
    def ThermalBlock(self):
        self.Blocks[self.BlockNo].AddItemThermal(Grass((50,40), 80, 100, self.EnvTemp))
        #Main road frame
        self.Blocks[self.BlockNo].AddItemThermal(MainRoad((50,3), 6, 90, self.EnvTemp))  #top main road
        self.Blocks[self.BlockNo].AddItemThermal(MainRoad((50,77), 6, 90, self.EnvTemp))  #bottom main road
        self.Blocks[self.BlockNo].AddItemThermal(MainRoad((3,40), 80, 6, self.EnvTemp))  #left main road
        self.Blocks[self.BlockNo].AddItemThermal(MainRoad((97,40), 80, 6, self.EnvTemp)) # right main road
        #Pond
        self.Blocks[self.BlockNo].AddItemThermal(Pond((84,16), 20, 20, self.EnvTemp))
        #Hut
        self.Blocks[self.BlockNo].AddItemThermal(Hut((50,20), 25, 30, self.EnvTemp, self.HutColor))
        self.Blocks[self.BlockNo].AddItemThermal(Hut((78,55), 32, 25, self.EnvTemp, self.HutColor))
        #Internal Roads
        self.Blocks[self.BlockNo].AddItemThermal(InternalRoad((45,53), 41, 9, self.EnvTemp))
        self.Blocks[self.BlockNo].AddItemThermal(InternalRoad((56,53), 9, 20, self.EnvTemp))
        self.Blocks[self.BlockNo].AddItemThermal(InternalRoad((80,32), 13, 9, self.EnvTemp))
        self.Blocks[self.BlockNo].AddItemThermal(InternalRoad((69,15), 9, 9, self.EnvTemp))
        
        for x in range(self.NoOfTrees):  #Inner loop to create 7 trees in each block
            self.Blocks[self.BlockNo].AddItemThermal(Tree((self.TreePosX[x], self.TreePosY[x]), self.EnvTemp, self.TreeSize[x], self.TreeRGB[x])) #Random locations

class HouseYard():
    
    def __init__(self, BlockNo, BlockList, EnvTemperature, TreePosX, TreePosY, NoOfTrees, TreeSize, TreeRGB):
        self.BlockNo = BlockNo
        self.BlockList = BlockList
        self.Blocks = self.BlockList
        self.EnvTemp = EnvTemperature
        self.TreePosX = TreePosX
        self.TreePosY = TreePosY
        self.NoOfTrees = NoOfTrees
        self.TreeSize = TreeSize
        self.TreeRGB = TreeRGB
        
    def RGBBlock(self):
    
        self.Blocks[self.BlockNo].AddItemRGB(Grass((50,40), 80, 100, self.EnvTemp))
        #Main road frame
        self.Blocks[self.BlockNo].AddItemRGB(MainRoad((50,3), 6, 90, self.EnvTemp))  #top main road
        self.Blocks[self.BlockNo].AddItemRGB(MainRoad((50,77), 6, 90, self.EnvTemp))  #bottom main road
        self.Blocks[self.BlockNo].AddItemRGB(MainRoad((3,40), 80, 6, self.EnvTemp))  #left main road
        self.Blocks[self.BlockNo].AddItemRGB(MainRoad((97,40), 80, 6, self.EnvTemp)) # right main road
        
        #House
        self.Blocks[self.BlockNo].AddItemRGB(House((32,33), 30, 45, self.EnvTemp))
        #Internal Road
        self.Blocks[self.BlockNo].AddItemRGB(InternalRoad((25,12), 12, 9, self.EnvTemp))
        #Pool
        self.Blocks[self.BlockNo].AddItemRGB(Pool((75,30), 38, 28, self.EnvTemp))
        #Garden
        gcol = np.asarray(mcolors.to_rgb("forestgreen")) #Garden color
        self.Blocks[self.BlockNo].AddItemRGB(GardenGround((33,61), 20, 45, self.EnvTemp))
        #Creation of the garden trees
        for y in range(2): 
            for x in range(5):
                self.Blocks[self.BlockNo].AddItemRGB(Garden((17 + (x*8), 57 + (y*8)), self.EnvTemp, 6,gcol))
        
        #Tree Creation
        for x in range(self.NoOfTrees): 
            self.Blocks[self.BlockNo].AddItemRGB(Tree((self.TreePosX[x], self.TreePosY[x]), self.EnvTemp, self.TreeSize[x], self.TreeRGB[x])) #Random locations
            
    def DarkRGBBlock(self):
    
        self.Blocks[self.BlockNo].AddItemDarkRGB(Grass((50,40), 80, 100, self.EnvTemp))
        #Main road frame
        self.Blocks[self.BlockNo].AddItemDarkRGB(MainRoad((50,3), 6, 90, self.EnvTemp))  #top main road
        self.Blocks[self.BlockNo].AddItemDarkRGB(MainRoad((50,77), 6, 90, self.EnvTemp))  #bottom main road
        self.Blocks[self.BlockNo].AddItemDarkRGB(MainRoad((3,40), 80, 6, self.EnvTemp))  #left main road
        self.Blocks[self.BlockNo].AddItemDarkRGB(MainRoad((97,40), 80, 6, self.EnvTemp)) # right main road
        
        #House
        self.Blocks[self.BlockNo].AddItemDarkRGB(House((32,33), 30, 45, self.EnvTemp))
        #Internal Road
        self.Blocks[self.BlockNo].AddItemDarkRGB(InternalRoad((25,12), 12, 9, self.EnvTemp))
        #Pool
        self.Blocks[self.BlockNo].AddItemDarkRGB(Pool((75,30), 38, 28, self.EnvTemp))
        #Garden
        gcol = np.asarray(mcolors.to_rgb("forestgreen")) #Garden color
        self.Blocks[self.BlockNo].AddItemDarkRGB(GardenGround((33,61), 20, 45, self.EnvTemp))
        #Creation of the garden trees
        for y in range(2): 
            for x in range(5):
                self.Blocks[self.BlockNo].AddItemRGB(Garden((17 + (x*8), 57 + (y*8)), self.EnvTemp, 6,gcol))
        
        #Tree Creation
        for x in range(self.NoOfTrees): 
            self.Blocks[self.BlockNo].AddItemRGB(Tree((self.TreePosX[x], self.TreePosY[x]), self.EnvTemp, self.TreeSize[x], self.TreeRGB[x])) #Random locations
    
    def ThermalBlock(self):
        self.Blocks[self.BlockNo].AddItemThermal(Grass((50,40), 80, 100, self.EnvTemp))
        #Main road frame
        self.Blocks[self.BlockNo].AddItemThermal(MainRoad((50,3), 6, 90, self.EnvTemp))  #top main road
        self.Blocks[self.BlockNo].AddItemThermal(MainRoad((50,77), 6, 90, self.EnvTemp))  #bottom main road
        self.Blocks[self.BlockNo].AddItemThermal(MainRoad((3,40), 80, 6, self.EnvTemp))  #left main road
        self.Blocks[self.BlockNo].AddItemThermal(MainRoad((97,40), 80, 6, self.EnvTemp)) # right main road
        
        #House
        self.Blocks[self.BlockNo].AddItemThermal(House((32,33), 30, 45, self.EnvTemp))
        #Internal Road
        self.Blocks[self.BlockNo].AddItemThermal(InternalRoad((25,12), 12, 9, self.EnvTemp))
        #Pool
        self.Blocks[self.BlockNo].AddItemThermal(Pool((75,30), 38, 28, self.EnvTemp))
        #Garden
        self.Blocks[self.BlockNo].AddItemThermal(GardenGround((33,61), 20, 45, self.EnvTemp))
        #Creation of the garden trees
        gcol = np.asarray(mcolors.to_rgb("forestgreen"))
        for y in range(2): 
            for x in range(5):
                self.Blocks[self.BlockNo].AddItemThermal(Garden((17 + (x*8), 57 + (y*8)), self.EnvTemp, 6, gcol))
        
        for x in range(self.NoOfTrees):  #Inner loop to create 7 trees in each block
            self.Blocks[self.BlockNo].AddItemThermal(Tree((self.TreePosX[x], self.TreePosY[x]), self.EnvTemp, self.TreeSize[x], self.TreeRGB[x])) #Random locations
            
class Forest():
    
    def __init__(self, BlockNo, BlockList, EnvTemperature, TreePosX, TreePosY, NoOfTrees, TreeSize, TreeRGB):
        self.BlockNo = BlockNo
        self.BlockList = BlockList
        self.Blocks = self.BlockList
        self.EnvTemp = EnvTemperature
        self.TreePosX = TreePosX
        self.TreePosY = TreePosY
        self.NoOfTrees = NoOfTrees
        self.TreeSize = TreeSize
        self.TreeRGB = TreeRGB
        
    def RGBBlock(self):
    
        self.Blocks[self.BlockNo].AddItemRGB(Grass((50,40), 80, 100, self.EnvTemp))
        #Main road frame
        self.Blocks[self.BlockNo].AddItemRGB(MainRoad((50,3), 6, 90, self.EnvTemp))  #top main road
        self.Blocks[self.BlockNo].AddItemRGB(MainRoad((50,77), 6, 90, self.EnvTemp))  #bottom main road
        self.Blocks[self.BlockNo].AddItemRGB(MainRoad((3,40), 80, 6, self.EnvTemp))  #left main road
        self.Blocks[self.BlockNo].AddItemRGB(MainRoad((97,40), 80, 6, self.EnvTemp)) # right main road
                
        #Adding trees  
        for x in range(self.NoOfTrees):  #Inner loop to create 7 trees in each block
            self.Blocks[self.BlockNo].AddItemRGB(Tree((self.TreePosX[x], self.TreePosY[x]), self.EnvTemp, self.TreeSize[x], self.TreeRGB[x])) #Random locations
            
    def DarkRGBBlock(self):
    
        self.Blocks[self.BlockNo].AddItemDarkRGB(Grass((50,40), 80, 100, self.EnvTemp))
        #Main road frame
        self.Blocks[self.BlockNo].AddItemDarkRGB(MainRoad((50,3), 6, 90, self.EnvTemp))  #top main road
        self.Blocks[self.BlockNo].AddItemDarkRGB(MainRoad((50,77), 6, 90, self.EnvTemp))  #bottom main road
        self.Blocks[self.BlockNo].AddItemDarkRGB(MainRoad((3,40), 80, 6, self.EnvTemp))  #left main road
        self.Blocks[self.BlockNo].AddItemDarkRGB(MainRoad((97,40), 80, 6, self.EnvTemp)) # right main road
                
        #Adding trees  
        for x in range(self.NoOfTrees):  #Inner loop to create 7 trees in each block
            self.Blocks[self.BlockNo].AddItemRGB(Tree((self.TreePosX[x], self.TreePosY[x]), self.EnvTemp, self.TreeSize[x], self.TreeRGB[x])) #Random locations
            
    def ThermalBlock(self):
        self.Blocks[self.BlockNo].AddItemThermal(Grass((50,40), 80, 100, self.EnvTemp))
        
        #Main road frame
        self.Blocks[self.BlockNo].AddItemThermal(MainRoad((50,3), 6, 90, self.EnvTemp))  #top main road
        self.Blocks[self.BlockNo].AddItemThermal(MainRoad((50,77), 6, 90, self.EnvTemp))  #bottom main road
        self.Blocks[self.BlockNo].AddItemThermal(MainRoad((3,40), 80, 6, self.EnvTemp))  #left main road
        self.Blocks[self.BlockNo].AddItemThermal(MainRoad((97,40), 80, 6, self.EnvTemp)) # right main road
                
        for x in range(self.NoOfTrees):  #Inner loop to create 7 trees in each block
            self.Blocks[self.BlockNo].AddItemThermal(Tree((self.TreePosX[x], self.TreePosY[x]), self.EnvTemp, self.TreeSize[x], self.TreeRGB[x])) #Random locations
