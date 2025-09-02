import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

t = np.arange(1,26)      #range of values from 1 to 24
temp = norm.pdf(t, 13, 6) # finding the normal distributed values with mean 13 and sd 6
y = np.round(temp * 500, decimals= 1) # multiplying the values by 500 to get a considerable figure and rounding off to 1 decimal.
print(temp)
print()
print(y)

fig, ax = plt.subplots()
ax.plot(t, y)

EnvTemp = {}  #Empty Dict

for time in range(1, 25): # from 1 to 24 values
    EnvTemp[time] = y[time]  # assign data from the array
    
print(EnvTemp)

for i in range(1,25):
    print(EnvTemp[i])

plt.show()

