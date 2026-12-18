import matplotlib.pyplot as plt

# Data points
x = [0, 1, 2, 3, 4]
y = [100, 90, 80, 60, 40]

# Calculate average
average_users = sum(y) // len(y)
print(average_users)

# Plot
plt.plot(x, y, marker='o')
plt.xlabel('Time (hours)')
plt.ylabel('Active Users')
plt.title('Active Users Over Time')
plt.grid(True)
plt.savefig('active_users.png')
plt.close()
