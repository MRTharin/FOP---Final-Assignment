import random
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors


''''
Shade1 = np.asarray(mcolors.to_rgb("palegreen"))
Shade2 = np.asarray(mcolors.to_rgb("greenyellow"))
Shade3 = np.asarray(mcolors.to_rgb("mediumspringgreen"))
Shade4 = np.asarray(mcolors.to_rgb("forestgreen"))  
GreenShadeList = [Shade1, Shade2, Shade3, Shade4]

RGBColPL =[]
for x in range(PLNoOfTrees):   
    Colour = random.choice(GreenShadeList)
    RGBColPL.append(Colour)
    
print(RGBColPL)

'''
PLNoOfTrees = 40
HYNoOfTrees = 10
FNoOfTrees = 100
NoOfTrees = [PLNoOfTrees,HYNoOfTrees, FNoOfTrees]

PLTreeSize = []
HYTreeSize = []
FTreeSize = []
TreeSizes = [PLTreeSize,HYTreeSize,FTreeSize ]

SizeList = [ 5, 6, 8]
'''
for y in TreeSizes:
    for z in range(3):
        for x in range(NoOfTrees[z]):
            Size = random.choice(SizeList)
            TreeSizes[z].append(Size)
'''

for x in range(len(TreeSizes)):
    for y in range(NoOfTrees[x]):
        Size = random.choice(SizeList)
        TreeSizes[x].append(Size)
    
#print(f"PLTreeSize length = {len(PLTreeSize)}")
#print(f"HYTreeSize len = {len(HYTreeSize)}")
#print(f"FTreeSize len = {len(FTreeSize)}")

#print(f"PLTreeSize  = {(PLTreeSize)}")
#print(f"HYTreeSize  = {(HYTreeSize)}")
#print(f"FTreeSize  = {(FTreeSize)}")
'''
PLXLim1 = 8
PLXLim2 = 34
PLXLims = [PLXLim1, PLXLim2]
 
HYXLim1 = 60
HYXLim2 = 90
HYXLims = [HYXLim1, HYXLim2]

FXLim1 = 10
FXLim2 = 90
FXLims = [FXLim1, FXLim2]

PLTreePositionX = []
HYTreePositionX = []
FTreePositionX = []


PLYLim1 = 7
PLYLim2 = 73  
PLYLims = [PLYLim1, PLYLim2]

HYYLim1 = 50
HYYLim2 = 73
HYYLims = [HYYLim1, HYYLim2]

FYLim1 = 10
FYLim2 = 70
FYLims = [FYLim1, FYLim2]
Ylims = [PLYLims, HYYLims, FYLims]

PLTreePositionY = []
HYTreePositionY = []
FTreePositionY = []
TreePositionY = [PLTreePositionY, HYTreePositionY, FTreePositionY]

for x in range(len(TreeSizes)):
    for y in range(2):
        PosY = random.randint((Ylims[x][y]) + 4 , (Ylims[x][y+1]) - 4)
        TreePositionY[x].append(PosY)
        print(Ylims[x][(y-1)+1])
        #print(f"x is {x} and y is {y}")
'''
'''     
print(f"PLTreePositionY length = {len(PLTreePositionY)}")
print(f"HYTreePositionY len = {len(HYTreePosit0Y)}")
print(f"FTreePositionY len = {len(FTreePositionY)}")

print(f"PLTreePositionY  = {(PLTreePositionY)}")
print(f"HYTreePositionY  = {(HYTreePositionY)}")
print(f"FTreePositionY  = {(FTreePositionY)}")       
'''

'''
for x in range(HYNoOfTrees):
    y = random.randint(HYYLim1 + 4 , HYYLim2 - 4) # limits +- half the largest tree Size so it stays on bound 
    HYTreePositionY.append(y)
'''
