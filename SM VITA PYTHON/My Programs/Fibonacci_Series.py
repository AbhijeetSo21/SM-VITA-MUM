import pandas as pd

# Creating DataFrame
data = {
    "Product": ["Pen", "Pencil", "Eraser", "Notebook"],
    "Price": [10, 5, 3, 50],
    "Quantity": [100, 200, 150, 75]
}

df = pd.DataFrame(data)

# a) Display full DataFrame
print("Full DataFrame:")
print(df)

# b) Display last two rows
print("\nLast two rows:")
print(df.tail(2))

# c) Display column names
print("\nColumn names:")
print(df.columns)
