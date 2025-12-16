import pandas as pd

a = [2,3,5,7]
var =  pd.Series(a)

print(var)
print(var[0])

# we can create our own labels for index

newvar = pd.Series(a, index = ["a","b","c","d"])
print(newvar)

calories = {"day1": 420, "day2": 380, "day3": 390}

series = pd.Series(calories)
print(series)