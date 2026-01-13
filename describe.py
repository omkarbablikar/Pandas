import pandas as pd

data = {
    "Name": ["Alice", "Bob", "Charlie"],
    "Age": [25, 30, 35],
    "City": ["New York", "Los Angeles", "Chicago"],
    "blood_group": ["A+", "B+", "O+"]
}

df = pd.DataFrame(data)
print(df)
print(df.describe())