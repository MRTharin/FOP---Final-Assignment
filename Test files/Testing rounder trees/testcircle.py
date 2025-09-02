##testcircle.py

import random
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import skimage
from skimage.draw import disk 

s = 10
Img = np.ones((s,s,4)) * np.asarray(mcolors.to_rgba("black", alpha = 0)) 
rr, cc = disk((s/2,s/2),s/2)
        
Img[rr,cc,:] = np.asarray(mcolors.to_rgba("greenyellow"))

plt.imshow(Img)
plt.show()
