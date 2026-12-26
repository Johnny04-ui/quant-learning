import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng()# create a random number generator


ts_lenth = 100
epsilon_list = []# list is a native python data structure

for i in range(ts_lenth) : 
    e = rng.standard_normal()
    epsilon_list.append(e)# append is a list method
    # btw, list has a useful method called "pop", by which removes the last member of the list
plt.plot(epsilon_list)
plt.show()


#list is zero based (as in C), so the first element in a list should be referenced by list_name[0]
