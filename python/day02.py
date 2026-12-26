import numpy as np
import matplotlib.pyplot as plt
'''
python package is a directory that contains:
1. python files
2: some compiled files that can be accessed by python (eg., functions from C)
3: a file called "__init__.py" 
print(np.__file__) can check the location of the director


subpackages are just subdirectories of another package
'''

rng = np.random.default_rng()# create a random number generator and name it as "rng"
epsilon_values = rng.standard_normal(100)# use the generator to generate 100 random values with a standard normal distribution
plt.plot(epsilon_values)
plt.show()



