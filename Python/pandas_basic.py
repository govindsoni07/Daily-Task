import pandas as pd
import numpy as np

df = pd.DataFrame({
    'A': [1, 2, np.nan, 4],
    'B': [np.nan, 5, 6, 7],
    'C': [8, 9, 10, np.nan]
})

print("Original Data:")
print(df)

print("\nIs Null:")
print(df.isna())

print("\nMissing Count:")
print(df.isna().sum())

print("\nRow-wise Count:")
print(df.isna().sum(axis=1))

print("\nAny Missing:")
print(df.isna().any())


print("\nFill NaN with 0:")
print(df.fillna(0))
