import numpy as np

rows = int(input("Enter number of rows for 2D array: "))
cols = int(input("Enter number of columns for 2D array: "))

two_d = np.array([[int(input(f"Enter element [{i+1}][{j+1}]: ")) for j in range(cols)] for i in range(rows)])

print("\n2D Array:")
print(two_d)

