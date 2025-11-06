import numpy as np

# 1D Array Input
n = int(input("Enter number of elements for 1D array: "))
one_d = np.array([int(input(f"Enter element {i+1}: ")) for i in range(n)])

print("\n1D Array:")
print(one_d)

