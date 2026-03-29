import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sales.csv")

print(df.head())

product_sales = df.groupby('Product')['Sales'].sum()

# 🔥 ADD THIS (INSIGHTS)
print("\nTotal Sales by Product:\n", product_sales)

top_product = product_sales.idxmax()
print("\nTop Selling Product:", top_product)

# 🔥 IMPROVED GRAPH
product_sales.plot(kind='bar', color=['blue', 'green', 'orange'], title="Sales by Product")

plt.xlabel("Product")
plt.ylabel("Sales")
plt.grid(True)

plt.show()