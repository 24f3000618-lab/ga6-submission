import matplotlib.pyplot as plt
import numpy as np

# Data from the chart
ages = [20, 30, 40, 50, 60, 70]
percentages = [100, 100, 100, 90, 70, 40]

# Plot
plt.figure(figsize=(8,5))
plt.plot(ages, percentages, marker='o', linestyle='-', color='blue')
plt.title('Percentage of People Who Can Hear a 20 kHz Tone by Age')
plt.xlabel('Age (years)')
plt.ylabel('Percentage (%)')
plt.xticks(ages)
plt.yticks(range(0, 110, 10))
plt.grid(True, linestyle='--', alpha=0.7)
plt.ylim(0, 110)

# Save the plot
plt.savefig('hearing_ability_by_age.png')
plt.close()

print('Plot saved as hearing_ability_by_age.png')

