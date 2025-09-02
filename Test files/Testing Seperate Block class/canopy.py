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
    - 29/9/24 - created all for park land block
'''
import random
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors

class Item():                   
    def __init__(self, pos):
        self.pos = pos
        
    def get_image(self):
        pass
    
    def get_toplef(self):
        pass


class House(Item):
    
    def __init__(self, pos, height, width):
        super().__init__(pos)
        self.height = height    
        self.width = width  
    
    def rgb_col(self):
        rgb_brown = np.asarray(mcolors.to_rgb("sienna"))
        self.colour = rgb_brown
        return self.colour
    
    def get_image(self):
        h = self.height
        w = self.width
        #print(s)
        img = np.ones((h,w,3)) * self.rgb_col() #row_y/col_x
        return img

    def get_topleft(self):
        xleft = self.pos[0] - self.width//2
        ytop = self.pos[1] - self.height//2
        return (xleft,ytop)
        
class MainRoad(House):
    def __init__(self, pos, height, width):
        super().__init__(pos, height, width)
        
    def rgb_col(self):
        rgb_gray = np.asarray(mcolors.to_rgb("gray"))
        self.colour = rgb_gray
        return self.colour
 
class Pond(House):
    def __init__(self, pos, height, width):
        super().__init__(pos, height, width)
        
    def rgb_col(self):
        rgb_lightskyblue = np.asarray(mcolors.to_rgb("lightskyblue"))
        self.colour = rgb_lightskyblue
        return self.colour

class Hut(House):
    def __init__(self, pos, height, width):
        super().__init__(pos, height, width)
        
    def rgb_col(self):
        c1 = np.asarray(mcolors.to_rgb("lightpink"))
        c2 = np.asarray(mcolors.to_rgb("plum"))
        c3 = np.asarray(mcolors.to_rgb("thistle"))
        
        col_list = [c1, c2, c3]
        
        self.colour = random.choice(col_list)
        return self.colour

class InternalRoad(House):
    def __init__(self, pos, height, width):
        super().__init__(pos, height, width)
        
    def rgb_col(self):
        rgb_khaki = np.asarray(mcolors.to_rgb("khaki"))
        self.colour = rgb_khaki
        return self.colour
        
class Tree(Item):
        
    def __init__(self, pos):
        super().__init__(pos)
        size_list = [ 3, 4, 5, 6]
        self.size = random.choice(size_list)
        
    def rgb_col(self):
        shade1 = np.asarray(mcolors.to_rgb("palegreen"))
        shade2 = np.asarray(mcolors.to_rgb("greenyellow"))
        shade3 = np.asarray(mcolors.to_rgb("mediumspringgreen"))
        shade4 = np.asarray(mcolors.to_rgb("forestgreen"))
        
        greenshade_list = [shade1, shade2, shade3, shade4]
        
        self.colour = random.choice(greenshade_list)
        return self.colour

    def get_image(self):
        s = self.size
        img = np.ones((s,s,3)) * self.rgb_col()
        return img

    def get_topleft(self):
        xleft = self.pos[0] - self.size//2
        ytop = self.pos[1] - self.size//2
        return (xleft,ytop)      
        
class Block():

    def __init__(self,topleft):       # size of Block square
        self.topleft = topleft  # (x,y) coord of topleft of Block
        self.items = []         # empty list to hold items

    def get_topleft(self):
        return self.topleft

    def add_item(self, item):
        self.items.append(item)

    def generate_image(self):
        rgb_limegreen = np.asarray(mcolors.to_rgb("mediumseagreen"))
        grid = np.ones((80,100,3)) * rgb_limegreen # temporary grid for Block img of 80 x 100

        for item in self.items:
            topleft = item.get_topleft() # topleft coord of item within Block
            img = item.get_image()       
            cx_start = topleft[0]          # x is columns
            ry_start = topleft[1]          # y is rows
            cx_stop = cx_start + img.shape[1]
            ry_stop = ry_start + img.shape[0]
            grid[ry_start:ry_stop,cx_start:cx_stop] = img[:,:] # overlay item on grid
        return grid
        
class ParkLand(Block):
    
    def __init__(self, blockno, blocklist):
        self.blockno = blockno
        self.blocklist = blocklist
        self.blocks = self.blocklist
        
    def RGB_block(self):
        
        #Main road frame
        self.blocks[self.blockno].add_item(MainRoad((50,3), 6, 90))  #top main road
        self.blocks[self.blockno].add_item(MainRoad((50,77), 6, 90))  #bottom main road
        self.blocks[self.blockno].add_item(MainRoad((3,40), 80, 6))  #left main road
        self.blocks[self.blockno].add_item(MainRoad((97,40), 80, 6)) # right main road
        #Pond
        self.blocks[self.blockno].add_item(Pond((84,16), 20, 20))
        #Hut
        self.blocks[self.blockno].add_item(Hut((50,20), 25, 30))
        self.blocks[self.blockno].add_item(Hut((78,55), 32, 25))
        #Internal Roads
        self.blocks[self.blockno].add_item(InternalRoad((45,53), 41, 9))
        self.blocks[self.blockno].add_item(InternalRoad((56,53), 9, 20))
        self.blocks[self.blockno].add_item(InternalRoad((80,32), 13, 9))
        self.blocks[self.blockno].add_item(InternalRoad((69,15), 9, 9))
        
        #Adding trees
        #Position limits(boundary of trees)
        xlim1 = 8
        xlim2 = 35
        ylim1 = 7
        ylim2 = 74
        
        NoOfTrees = 40
        
        #Storing the x value positions of trees
        treePos_x = []
        for x in range(NoOfTrees):
            y = random.randint(xlim1 + 3 , xlim2 - 3) # limits +- the largest tree size so it stays on bound 
            treePos_x.append(y)
        
        #Storing the y value positions of trees
        treePos_y = []
        for x in range(NoOfTrees):
            y = random.randint(ylim1 + 3 , ylim2 - 3) # limits +- the largest tree size so it stays on bound 
            treePos_y.append(y)
        
        for x in range(NoOfTrees):  #Inner loop to create 7 trees in each block
            self.blocks[self.blockno].add_item(Tree((treePos_x[x], treePos_y[x]))) #Random locations

        
