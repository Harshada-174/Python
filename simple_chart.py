import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [10, 20, 15, 25, 30]

# Create a simple line chart
plt.plot(x, y, marker='o', color='b', linestyle='-', linewidth=2)

# give labels and title
plt.title("Simple Line Chart Example")
plt.xlabel("X-Axis")
plt.ylabel("Y-Axis")

# Show chart
plt.show()



