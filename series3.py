import pandas as pd
calories = {"day1": 420, "day2": 357, "day3": 560}
myvar=pd.Series(calories, index= ["day1","day2"])
print(myvar)