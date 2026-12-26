import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng()

T = 50
r = 0.025
bank_account = np.empty(T + 1)# create an empty numpy array with a lenth of T + 1
bank_account[0] = 10

for t in range(T) :
    bank_account[t + 1] = (1 + r) * bank_account[t]

plt.plot(bank_account, label = "bank account balance")
plt.legend()
plt.show()

'''
 Remark: 
 by creating an empty numpy array using np.empty()
 we save time compared with the append method,
 since "append" is asking for storage space from the operation system every time its executing
'''
