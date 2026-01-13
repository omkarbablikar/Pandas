import pandas as pd

data = {
    "Name": ["Omkar", "Sainath", "Ganesh", "Chotu"],
    "Salary": [100,200,300,400],
    "Performance" : [85, 90, 100, 30],
    "Age": [12,23,34,45]

}

df = pd.DataFrame(data)
print(df)

print(df["Name"], df["Salary"], df["Performance"])

# Filtering based on condition
high_salary =   df[(df["Salary"] > 200) & (df["Performance"]  > 50) & (df['Age'] < 40  )]
print(high_salary)


# using or condition
or_condition = df[(df["Salary"] > 200) | (df["Performance"] > 90)]
print(or_condition)

# using not condition
not_condition = df[~(df["Performance"] > 90)]
print(not_condition)

# filtering using isin() method
names = ["Omkar", "Chotu"]
filtered_names = df[df["Name"].isin(names)]
print(filtered_names)

