#test3dcsv.py ---> Creation of CSV Files

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors

Shape = np.ones((6,6,3))

DriedPlants = Shape * np.asarray(mcolors.to_rgb("darkgoldenrod"))
FreshPlants = Shape * np.asarray(mcolors.to_rgb("mediumseagreen"))
StrongPlants = Shape * np.asarray(mcolors.to_rgb("forestgreen"))

DriedPlantsReshaped = DriedPlants.reshape(DriedPlants.shape[0], DriedPlants.shape[1]*DriedPlants.shape[2])
FreshPlantsReshaped = FreshPlants.reshape(FreshPlants.shape[0], FreshPlants.shape[1]*FreshPlants.shape[2])
StrongPlantsReshaped = StrongPlants.reshape(StrongPlants.shape[0], StrongPlants.shape[1]*StrongPlants.shape[2])
print(f"Reshaped is {DriedPlantsReshaped}")

np.savetxt("DriedPlants.csv", DriedPlantsReshaped, delimiter = ",")
np.savetxt("FreshPlants.csv", FreshPlantsReshaped, delimiter = ",")
np.savetxt("StrongPlants.csv", StrongPlantsReshaped, delimiter = ",")

mycsv = open("DriedPlant.csv", "r")
print(f"CSV file contains: {mycsv.read()}")

print("\n")

csvdata = np.loadtxt("DriedPlant.csv", delimiter = ',').astype(float)
print(f"CSV data is {csvdata}")

OriShapeArr = csvdata.reshape(Shape.shape[0], Shape.shape[1], Shape.shape[2])
print(f"Back to original shape: {OriShapeArr}")

print(f"Back to original shape: {OriShapeArr.shape}")
