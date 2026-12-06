
import pandas as pd

df = pd.read_csv(r"C:\Users\Sivai\Python\Sales Analytics(Pandas)\sales.csv")

print(df)


# First 5 rows
print(df.head())

# Last 5 rows
print(df.tail())

# Number of rows and columns
print(df.shape)

# Column names
print(df.columns)

# Dataset information
df.info()

# Statistical summary
print(df.describe())
