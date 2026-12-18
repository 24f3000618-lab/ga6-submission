import pandas as pd
import matplotlib.pyplot as plt

# Read the CSV file
csv_file = 'active_users.csv'
data = pd.read_csv(csv_file)

# Plot the data
plt.figure(figsize=(8,5))
plt.plot(data['Day'], data['ActiveUsers'], marker='o', linestyle='-', color='blue')
plt.title('Number of Active Users Over Time')
plt.xlabel('Day')
plt.ylabel('Number of Active Users')
plt.grid(True)
plt.xticks(range(0, 21, 5))
plt.yticks(range(0, 1100, 200))

# Save the plot
plt.savefig('active_users_plot.png')
plt.close()
