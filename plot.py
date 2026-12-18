import matplotlib.pyplot as plt

# Data points
x = [0, 10, 20, 30, 40, 50, 60, 70]
y = [100, 100, 80, 60, 60, 40, 20, 0]

plt.figure(figsize=(8,5))
plt.plot(x, y, marker='o', linestyle='-', color='b')
plt.title('Concentration of Drug in Blood Over Time')
plt.xlabel('Time (minutes)')
plt.ylabel('Concentration (mg/L)')
plt.grid(True)
plt.savefig('plot.png')
plt.close()
