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

class Tree():

    def __init__(self, pos, colour, size):
        self.pos = pos
        self.colour_code = colour
        self.size = size     # symmetrical, if noy, need height and width

    def get_image(self):
        s = self.size
        #print(s)
        img = np.ones((s,s)) * self.colour_code #row_y/col_x
        return img

    def get_coord(self):
        return self.pos

    def get_topleft(self):
        xleft = self.pos[0] - self.size//2
        ytop = self.pos[1] - self.size//2
        return (xleft,ytop)

    def get_size(self):
        return self.size

    def get_colour(self):
        return self.colour_code

    def set_size(self, size):
        self.size = size

    def set_colour(self, colour):
        self.colour_code = colour  # letter code for scatter plot

    def __str__(self):
        return f"Tree: {self.pos}"

class Block():

    def __init__(self,topleft):       # size of Block square
        self.topleft = topleft  # (x,y) coord of topleft of Block
        self.items = []         # empty list to hold items

    def get_topleft(self):
        return self.topleft

    def add_item(self, item):
        self.items.append(item)

    def generate_image(self):
        grid = np.zeros((20,40)) # temporary grid for Block img of 20 x 40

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

class House():

    def __init__(self, pos, colour, height, width):
        self.pos = pos
        self.colour_code = colour
        self.height = height    #Height and width parameters
        self.width = width      

    def get_image(self):
        h = self.height
        w = self.width
        #print(s)
        img = np.ones((h,w)) * self.colour_code #row_y/col_x
        return img

    def get_coord(self):
        return self.pos

    def get_topleft(self):
        xleft = self.pos[0] - self.width//2
        ytop = self.pos[1] - self.height//2
        return (xleft,ytop)

    def get_size(self):
        s = (self.height, self.width)
        return s

    def get_colour(self):
        return self.colour_code

    def set_size(self, height, width):
        self.height = height
        self.width = width

    def set_colour(self, colour):
        self.colour_code = colour

    def __str__(self):
        return f"Tree: {self.pos}"
        
class Pond():

    def __init__(self, pos, height, width):
        self.pos = pos
        self.colour_code = 5
        self.height = height    #Height and width parameters
        self.width = width      

    def get_image(self):
        h = self.height
        w = self.width
        #print(s)
        img = np.ones((h,w)) * self.colour_code #row_y/col_x
        return img

    def get_coord(self):
        return self.pos

    def get_topleft(self):
        xleft = self.pos[0] - self.width//2
        ytop = self.pos[1] - self.height//2
        return (xleft,ytop)

    def get_size(self):
        s = (self.height, self.width)
        return s

    def get_colour(self):
        return self.colour_code

    def set_size(self, height, width):
        self.height = height
        self.width = width

    def set_colour(self, colour):
        self.colour_code = colour

    def __str__(self):
        return f"Tree: {self.pos}"
        
class Road():

    def __init__(self, pos):
        self.pos = pos
        #self.size = size     # symmetrical, if noy, need height and width
        self.harray = []
        
    def get_image(self):
        hlist = []
        fileobj = open('roadblock.csv','r', encoding='utf-8-sig') 
        for line in fileobj:
            line_s = line.strip()
            ints = [float(x) for x in line_s.split(',')] # list comprehension
            hlist.append(ints)
        fileobj.close()

        self.harray = np.array(hlist) # heat source array to maintain the heat generation in the simulation
        print(self.harray)
        return self.harray

    def get_topleft(self):
        size = len(self.harray)
        size2 =len(self.harray)
        xleft = self.pos[0] -size//2
        ytop = self.pos[1] - 10//2
        return (xleft,ytop)
        
    def get_coord(self):
        return self.pos
        
    def get_size(self):
        return self.size

    def set_size(self, size):
        self.size = size
 
    def __str__(self):
        return f"Road: {self.pos}"
