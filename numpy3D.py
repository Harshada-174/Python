import numpy as np

x = int(input("Enter number of 2D matrices: "))
rows = int(input("Enter number of rows:"))
cols = int(input("Enter number of columns:"))

three_d = np.array([
    [[int(input(f"Enter element [{i+1}] [{j+1}][{k+1}]: ")) for k in range(cols)]
    for j in range(rows)] for i in range(x)
])

print("\n3D Array:")
print(three_d)