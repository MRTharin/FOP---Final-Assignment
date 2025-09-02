'''
maindemo.py - Code for practest3 task 4

Student Name: Rovindu Tharin
Student ID  :22188221

Version History:
    - 11/9/24 - original version released
    - 15/9/24, 16/9/24, 17/9/24 - completed the task 4
    - 24/9/24 - tested the pond items
    - 29/9/24 - adjusted the code for 3d array rgb format
'''
import random
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as colors

from canopy import *

def generate_image(b, mshape):
    rgb_mediumseagreen= np.asarray(mcolors.to_rgb("mediumseagreen"))
    grid = np.ones((mshape[0]*80, mshape[1]*100, 3)) * rgb_mediumseagreen  # 80 x 100 grid with colour map of 7.5
    
    for block in b:
        (cx_start,ry_start) = block.get_topleft() # x,y mapping to column,row
        grid[ry_start:ry_start+80,cx_start:cx_start+100,:] = block.generate_image()[:,:,:]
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
    #blocksize = 20       #20x20 block size
    map_shape = (numrows,numcols)    
    blocks = []

    #*Creation of blocks
    blocks.append(Block((0,0)))         #Block1
    
    ParkLand(0,blocks).RGB_block()

    plt.imshow(generate_image(blocks, map_shape), vmin=0, vmax=14)
    plt.show()

if __name__ == "__main__":
    main()
    
