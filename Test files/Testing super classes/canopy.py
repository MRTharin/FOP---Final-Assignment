'''
canopy.py - module of files for canopy simulations

Student Name: Rovindu Tharin 
Student ID  : 22188221

Version History:
    - 9/11/24 - original version released (temp_basecode.zip)
    - 11/9/24 - extended version released for tasks 3 & 4
    - 14/9/24 - added a house class required for the task3 and 4
    - 23/9/24 - added the class of pond
'''
import random
import numpy as np
import matplotlib.pyplot as plt


class Block():

    def __init__(self,topleft):       # size of Block square
        self.topleft = topleft  # (x,y) coord of topleft of Block
        self.items = []         # empty list to hold items

    def get_topleft(self):
        return self.topleft

    def add_item(self, item):
        self.items.append(item)

    def generate_image(self):
        grid = np.zeros((80,100)) + 8 # temporary grid for Block img of 50 x 100

        for item in self.items:
            topleft = item.get_topleft() # topleft coord of item within Block
            img = item.get_image()       # 1D image of item (not 3D rgb)
            cx_start = topleft[0]          # x is columns
            ry_start = topleft[1]          # y is rows
            cx_stop = cx_start + img.shape[1]
            ry_stop = ry_start + img.shape[0]
            grid[ry_start:ry_stop,cx_start:cx_stop] = img[:,:] # overlay item on grid
            #plt.plot((np.zeros(self.size))+cx_start, np.arange(0,self.size), color = "r")
        

            #plt.plot(grid[0:20])
                                   
        #print(grid)
        return grid
    #def redframe(self):
        #plt.plot(np.zeros(self.size), np.arange(0,self.size), color ="r")

    def __str__(self):
        return f"Block: {self.topleft}, #items = {len(self.items)}"

class Item():                   
    def __init__(self, pos):
        self.pos = pos
        
    def get_image(self):
        pass
    
    def get_toplef(self):
        pass
        
class Tree(Item):

    def __init__(self, pos, colour, size):
        super().__init__(pos)
        self.pos = pos
        self.colour_code = colour
        self.size = size     # symmetrical, if noy, need height and width

    def get_image(self):
        s = self.size
        #print(s)
        img = np.ones((s,s)) * self.colour_code #row_y/col_x
        return img

    def get_topleft(self):
        xleft = self.pos[0] - self.size//2
        ytop = self.pos[1] - self.size//2
        return (xleft,ytop)       

class House(Item):

    def __init__(self, pos, colour, height, width):
        super().__init__(pos)
        self.colour_code = colour
        self.height = height    
        self.width = width      

    def get_image(self):
        h = self.height
        w = self.width
        #print(s)
        img = np.ones((h,w)) * self.colour_code #row_y/col_x
        return img

    def get_topleft(self):
        xleft = self.pos[0] - self.width//2
        ytop = self.pos[1] - self.height//2
        return (xleft,ytop)
        
class Pond(Item):

    def __init__(self, pos, height, width):
        super().__init__(pos)
        self.colour_code = 5
        self.height = height    
        self.width = width      
        
    def get_image(self):
        h = self.height
        w = self.width
        img = np.ones((h,w)) * self.colour_code 
        return img

    def get_topleft(self):
        xleft = self.pos[0] - self.width//2
        ytop = self.pos[1] - self.height//2
        return (xleft,ytop)

        
class Road(Item):
    def __init__(self, pos):
        super().__init__(pos)
        self.pos = pos
        self.harray = []
        
    def get_image(self):
        alist = []
        fileobj = open('csvFiles/roadblock2.csv','r', encoding='utf-8-sig') 
        for line in fileobj:
            line_s = line.strip()
            ints = [float(x) for x in line_s.split(',')] 
            alist.append(ints)
        fileobj.close()

        self.harray = np.array(alist) 
        return self.harray

    def get_topleft(self):
        xleft = self.pos[0] - 100//2
        ytop = self.pos[1] - 8//2
        return (xleft,ytop)

