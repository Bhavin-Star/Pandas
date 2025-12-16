import pandas as pd

df = pd.read_csv('data.csv')
print(df) #prints the 1st and last 5 rows in data frame

#print(df.to_string()) #prints entire data
print()

print(df.head(10)) #if we do not pass any arguement inside head by default it is 5

print(df.tail())
#prints last 5 elements 
# as we have not passed any arguement it takes a default value of 5
