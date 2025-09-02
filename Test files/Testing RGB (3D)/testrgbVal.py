import numpy as np
import matplotlib.colors as mcolors
import matplotlib.pyplot as plt

harray = []
alist = []
fileobj = open('csvFiles/road_top.csv','r', encoding='utf-8-sig') 
for line in fileobj:
    line_s = line.strip()
    ints = [float(x) for x in line_s.split(',')] 
    alist.append(ints)
fileobj.close()

harray = np.array(alist)
#h3d = harray.reshape()
#print(harray)

rgb_Grey = np.asarray(mcolors.to_rgb("darkgrey"))
rgb_White = np.asarray(mcolors.to_rgb("white"))

#w = np.where(harray == 0.5, 1, 0)
#print(w)

grid = np.ones((10,10,3))* rgb_Grey

gridn = grid[]
#print(grid)

#print(gridn)

plt.imshow(grid)
plt.show()


