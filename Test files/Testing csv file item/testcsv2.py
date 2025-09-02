import numpy as np

hlist = []
fileobj = open('roadblock.csv','r', encoding='utf-8-sig') 
for line in fileobj:
    line_s = line.strip()
    ints = [float(x) for x in line_s.split(',')] # list comprehension
    hlist.append(ints)
fileobj.close()

harray = np.array(hlist)
print(harray)
print("rows",len(harray))
print("columns",len(harray[0]))
