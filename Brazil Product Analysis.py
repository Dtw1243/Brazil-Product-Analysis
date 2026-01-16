# Step 1: Import libraries and connect to SQLite
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

# Connect to SQLite database
conn = sqlite3.connect('olist.db')

# Step 2: SQL query to get Top 10 Product Categories by Revenue
query = """
SELECT p.product_category_name, 
       SUM(oi.price) AS revenue
FROM order_items oi
JOIN products p 
  ON oi.product_id = p.product_id
GROUP BY p.product_category_name
ORDER BY revenue DESC
LIMIT 10;
"""

# Step 3: Pull SQL data into a pandas DataFrame
top_categories_df = pd.read_sql(query, conn)

# Inspect the DataFrame
print(top_categories_df)

# Step 4: Visualize Top 10 Product Categories
plt.figure(figsize=(10,6))
plt.barh(top_categories_df['product_category_name'], top_categories_df['revenue'], color='skyblue')
plt.title('Top 10 Product Categories by Revenue')
plt.xlabel('Revenue (BRL)')
plt.ylabel('Product Category')
plt.gca().invert_yaxis()  # Highest revenue on top
plt.show()


# Step 5: Save DataFrame to CSV for documentation
top_categories_df.to_csv('top_product_categories.csv', index=False)