import matplotlib.pyplot as plt

months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
product_a = [10, 12, 11, 13, 14, 15]
product_b = [15, 14, 13, 16, 15, 14]
product_c = [20, 18, 17, 19, 20, 21]

plt.figure(figsize=(8,5))
plt.plot(months, product_a, marker='o', color='blue', label='Product A')
plt.plot(months, product_b, marker='o', color='orange', label='Product B')
plt.plot(months, product_c, marker='o', color='green', label='Product C')

plt.title('Average Price per Month')
plt.xlabel('Month')
plt.ylabel('Price')
plt.legend()
plt.grid(True)
plt.savefig('plot.png')
plt.close()
