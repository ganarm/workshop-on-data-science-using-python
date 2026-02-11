import pandas as pd

data = {
    'Name': ['Amit', 'Neha', 'Ravi', 'Priya', 'Neha'],
    'Age': [20, 22, 21, None, 22],
    'Marks': [85, 90, 78, 88, 90],
    'City': ['Pune', 'Mumbai', 'Pune', 'Delhi', 'Mumbai']
}

df = pd.DataFrame(data)
# print("DataFrame:\n", df)

# print("First 2 rows:\n", df.head(2))
# print("Last 2 rows:\n", df.tail(2))

# print("Shape of DataFrame:", df.shape)

# print("Data types of each column:\n", df.dtypes)

# print("Columns in DataFrame:", df.columns)

# print("Only Name Columns:\n",df['Name'])
# print("Name & Marks Columns:\n",df[['Name','Marks']])

print("Using loc (row 0, Name)\n",df.loc[0,'Name'])
print("Using iloc (row 0, col 0)\n",df.iloc[0,0])
print("Using loc (rows 0-2, Name & Marks):\n",df.loc[0:2, ['Name','Marks']])
print("Using loc (rows 0-2, Name & Marks):\n",df.loc[0:2, ['Name','Marks']])