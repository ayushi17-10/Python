import pandas as pd
dta = pd.read_csv('data.csv')
dta.dropna(inplace=True)
#new_dta = dta.dropna()
print(dta)