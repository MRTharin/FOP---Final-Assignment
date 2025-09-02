'''
task4.py - Code for practest3 task 4

Student Name: Rovindu Tharin
Student ID  :22188221

Version History:
    - 11/9/24 - original version released
    - 15/9/24, 16/9/24, 17/9/24 - completed the task 4
    - 24/9/24 - tested the pond items
'''
import random
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as colors

from canopy import *

def generate_image(b, mshape):
    grid = np.zeros((mshape[0]*20, mshape[1]*40))+4.5
    #print(grid)
    for block in b:
        (cx_start,ry_start) = block.get_topleft() # x,y mapping to column,row
        #print(block, cx_start, ry_start)
        grid[ry_start:ry_start+20,cx_start:cx_start+40] = block.generate_image()[:,:]
    return grid

def main():
    numrows = int(input("Enter number of rows in grid: "))            
    while(numrows<=0 or numrows>20):                                    #while the value is not in between 1 and 20
        print("Out of range, please enter a number between 5 and 20!")  
        numrows = int(input("Enter number of rows in grid: "))          

    numcols = int(input("Enter number of columns in grid: "))           
    while(numcols<=0 or numcols>20):                                    #while the value is not in between 1 and 20
        print("Out of range, please enter a number between 5 and 20!")  
        numcols = int(input("Enter number of columns in grid: ")) 
    
    #*Map and block configuration
    blocksize = 20       #20x20 block size
    map_shape = (numrows,numcols)    # 2x3 map grid
    blocks = []

    #*Creation of blocks
    blocks.append(Block((0,0)))         #Block1
    
    #*Creation of items

    #Block1(top 1) items
    blocks[0].add_item(Tree((2,4), 3, 3))
    blocks[0].add_item(Tree((5,15), 3, 3))
    blocks[0].add_item(Pond((25,10),4,9))

    custom_cmap = colors.LinearSegmentedColormap.from_list("custom_map", ["darkgoldenrod", "forestgreen", "darkred"])
    
    plt.imshow(generate_image(blocks, map_shape), vmin=0, vmax=10, cmap = custom_cmap)
    plt.colorbar()
    plt.show()

if __name__ == "__main__":
    main()
