import pandas as pd

data = {
    "Name" : ["omkar", "sainath", "bablikar"],
    "Age" : [10,20,30],
    "City" : ["Nagpur","jalna", "Delhi"]
}

df = pd.DataFrame(data)
print(df)

# df.to_csv("output1.csv",index=False)
# df.to_excel("output1.xlsx", index=False)
df.to_json("output1.json", orient="records") #orient parameter defines the format of the JSON output