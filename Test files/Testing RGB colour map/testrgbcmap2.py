'''
testrgb.py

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
    grid = np.zeros((mshape[0]*20, mshape[1]*40)) + 4.5
    #print(grid)
    for block in b:
        (cx_start,ry_start) = block.get_topleft() # x,y mapping to column,row
        #print(block, cx_start, ry_start)
        grid[ry_start:ry_start+20,cx_start:cx_start+40] = block.generate_image()[:,:]
    return grid

def main():
    #*Map and block configuration
    blocksize = 20       #20x20 block size
    map_shape = (2,1)    # 2x3 map grid
    blocks = []

    #*Creation of blocks
    blocks.append(Block((0,0)))         #Block1
    
    #*Creation of items

    #Block1(top 1) items
    blocks[0].add_item(Tree((2,4), 3, 3))
    blocks[0].add_item(Tree((5,15), 3, 3))
    blocks[0].add_item(Tree((15,6), 5, 4))
    blocks[0].add_item(House((12,13), 7, 6, 8))
    blocks[0].add_item(Pond((25,10),4,9))

    #for y in [1,3,5]:       #Outer loop to create the trees in second row blocks
        #for x in range(7):  #Inner loop to create 7 trees in each block
            #blocks[y].add_item(Tree((random.randint(2,17), random.randint(2,17)), random.choice(shadesOfGreen), 3)) #Random locations 

    #*Creation of the red line frame
    #for x in range(len(blocks)):            #for loop to iterate the two red lines in each block
        #plt.plot((np.zeros(blocksize+1))+blocks[x].get_topleft()[0] ,np.arange(blocks[x].get_topleft()[1],(blocks[x].get_topleft()[1])
            #+blocksize +1), color = "red")  #x_val is an constant array and v_val is an arange array to match the vertical line shape
        
        #plt.plot((np.arange(blocks[x].get_topleft()[0],(blocks[x].get_topleft()[0]) + blocksize +1)), ((np.zeros(blocksize+1))+
            #blocks[x].get_topleft()[1]), color = "red") #x_val is an arange array and y_val is an constant array for a horizontal line

    custom_cmap = colors.LinearSegmentedColormap.from_list("custom_map", ["white", "darkgrey", "bisque","lightskyblue","deepskyblue","mediumaquamarine", "springgreen","limegreen", "mediumseagreen","lightpink", "crimson", "burlywood", "goldenrod","darkgoldenrod"])

    plt.title("Task 4:(2, 3) grid of blocks with houses and trees") 
    plt.imshow(generate_image(blocks, map_shape), vmin=0, vmax=14, cmap = custom_cmap)
    plt.colorbar()
    plt.show()

if __name__ == "__main__":
    main()
