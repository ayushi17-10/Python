import pandas as pd
df = pd.read_csv('data.csv')
x =df["Calories"].mode()[0]
#x=df["Calories"].median()
#x=df["Calories"].mean()
df.fillna({"Calories": x}, inplace=True)
print(x)