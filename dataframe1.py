import pandas as pd
data = {
    "calories":[420,380,370],
    "duration":[50,40,70]
}
myvar = pd.DataFrame(data, index = ["day1","day2","day3"])
print(myvar)
print(myvar.loc["day3"])