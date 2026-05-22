import matplotlib.pyplot as plt

# Data
products = ['Product A', 'Product B', 'Product C', 'Product D']
sales = [50, 150, 100, 200]

# Plotting
plt.bar(products, sales, color='blue')

# Adding title and labels
plt.title('Sales of Products')
plt.xlabel('Products')
plt.ylabel('Sales')

# Display the plot
plt.show()
