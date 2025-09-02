'''
testsuper.py - test for super classes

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
    grid = np.zeros((mshape[0]*80, mshape[1]*100))+ 7.5   # 80 x 100 grid with colour map of 7.5
    #print(grid)
    for block in b:
        (cx_start,ry_start) = block.get_topleft() # x,y mapping to column,row
        #print(block, cx_start, ry_start)
        grid[ry_start:ry_start+80,cx_start:cx_start+100] = block.generate_image()[:,:]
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
    map_shape = (numrows,numcols)    
    blocks = []

    #*Creation of blocks
    blocks.append(Block((0,0)))         #Block1
    
    
    #Block1(top 1) items
    blocks[0].add_item(Tree((2,4), 3, 3))
    blocks[0].add_item(Tree((5,15), 3, 3))
    blocks[0].add_item(Tree((15,6), 5, 4))
    blocks[0].add_item(House((12,13), 7, 6, 8))
    blocks[0].add_item(Pond((25,10),4,9))
    
    blocks[0].add_item(Road((50,4)))

    #Creation of custom cmap
    custom_cmap = colors.LinearSegmentedColormap.from_list("custom_map", ["white", "darkgrey", "bisque","lightskyblue","deepskyblue","mediumaquamarine", "springgreen","limegreen", "mediumseagreen","lightpink", "crimson", "burlywood", "goldenrod","darkgoldenrod"])

    plt.title("Task 4:(2, 3) grid of blocks with houses and trees") 
    plt.imshow(generate_image(blocks, map_shape), vmin=0, vmax=14, cmap = custom_cmap)
    plt.colorbar()
    plt.show()

if __name__ == "__main__":
    main()
