# Question 2 solution

# a) Calculate the average sales over the 5 years
sales = [50, 60, 55, 70, 65]
average_sales = sum(sales) / len(sales)

# b) Calculate the percentage change in sales from 2018 to 2022
percentage_change = ((sales[-1] - sales[0]) / sales[0]) * 100

# c) Python function to calculate average sales

def average_sales_func(sales_list):
    return sum(sales_list) / len(sales_list)

# Test the function
assert average_sales_func(sales) == average_sales

# Print results
print(f"Average sales over 5 years: {average_sales}")
print(f"Percentage change from 2018 to 2022: {percentage_change:.2f}%")
