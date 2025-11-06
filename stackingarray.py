import numpy as np

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])


hstack = np.hstack((a, b))     #hstack = horizontal stack
print("Horizontal Stack:", hstack)


vstack = np.vstack((a, b))   #vstack = vertical stack
print("Vertical Stack:\n", vstack)
