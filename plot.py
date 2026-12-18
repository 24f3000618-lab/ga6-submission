import matplotlib.pyplot as plt

# Data from the chart
x = [0, 1, 2, 3, 4]
y = [100, 80, 60, 40, 20]

plt.figure(figsize=(6,4))
plt.plot(x, y, marker='o', linestyle='-', color='blue')
plt.title('Sample Data Plot')
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.grid(True)
plt.savefig('plot.png')
plt.close()

