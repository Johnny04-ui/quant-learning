import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng()# create a random number generator

ts_lenth = 100
epsilon_values = []
i = 0

while i < ts_lenth :
    e = rng.standard_normal()
    epsilon_values.append(e)
    i += 1

plt.plot(epsilon_values)
plt.show()
