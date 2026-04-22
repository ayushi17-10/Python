import pandas as pd
df = pd.read_csv('data.csv')
df['Date']= pd.to_datetime(df['Date'],errors='coerce')
df.dropna(subset=['Date'],inplace=True)
print(df.to_string())