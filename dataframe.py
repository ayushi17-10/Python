import pandas as pd
data = {
    "calories":[420,380,370],
    "duration":[50,40,70]
}
myvar = pd.DataFrame(data)
print(myvar)
print(myvar.loc[0])