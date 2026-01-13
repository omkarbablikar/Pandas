import pandas as pd

#read csv file from dataframe
df = pd.read_csv('sample_data.csv', encoding='utf-8')
print(df)

df = pd.read_excel('sample_data.xlsx')
print(df)

df = pd.read_json('sample_data.json')
print(df)