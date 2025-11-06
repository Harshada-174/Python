arr = np.array([1, 2, 3, 4, 5, 6])

# Split into 3 equal parts means output is : array[1,2], array[3,4], array[5,6]

split_arr = np.split(arr, 3)
print("Split Array:", split_arr)
