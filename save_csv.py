import pandas as pd

data = {
    "Name": ["Alice", "Bob", "Charlie"],
    "Age": [25, 30, 35],
    "City": ["New York", "Los Angeles", "Chicago"],
    "blood_group": ["A+", "B+", "O+"]
}

df = pd.DataFrame(data)
print(df)

df.to_csv('output.csv',index=False)
print("DataFrame saved to output.csv")

df.to_excel('output.xlsx', index=False)
print("DataFrame saved to output.xlsx")

df.to_json('output.json', orient='records', lines=True)
print("DataFrame saved to output.json")

lst = ['Geeks', 'for' , 'Geeks', 'is', 'portal', 'for', 'geeks', 'to', 'learn', 'more']
df = pd.DataFrame(lst, columns=['Words'])
print(df)

print(df.info())