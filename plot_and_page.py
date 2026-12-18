import matplotlib.pyplot as plt
import numpy as np

# Data from the chart
ages = [0, 10, 20, 30, 40, 50, 60, 70, 80]
percentages = [100, 100, 100, 100, 90, 70, 40, 20, 10]

# Plotting
plt.figure(figsize=(8, 5))
plt.plot(ages, percentages, marker='o', linestyle='-', color='blue')
plt.title('Percentage of People Who Can Swim by Age')
plt.xlabel('Age')
plt.ylabel('Percentage (%)')
plt.grid(True)
plt.xticks(np.arange(0, 90, 10))
plt.yticks(np.arange(0, 110, 10))
plt.ylim(0, 110)
plt.savefig('swimming_ability_by_age.png')
plt.close()

# Create a simple HTML page to display the chart
html_content = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Swimming Ability by Age</title>
</head>
<body>
    <h1>Percentage of People Who Can Swim by Age</h1>
    <img src="swimming_ability_by_age.png" alt="Swimming Ability by Age Chart">
</body>
</html>
'''

with open('index.html', 'w') as f:
    f.write(html_content)

