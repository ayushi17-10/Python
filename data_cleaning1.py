import pandas as pd
dta = pd.read_csv('data.csv')
#dta.fillna(130,inplace=True)
dta.fillna( {"calories":130},inplace=True )
print(dta.to_string())