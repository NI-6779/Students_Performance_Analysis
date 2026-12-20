import pandas as pd 
# Load dataset
df = pd.read_csv("students_performance.csv")
print(df)

# Dataset inspection 
print(df.head())
print(df.shape)
print(df.columns)
print(df.info())
print(df.describe())

# add features
df["Total"] = df["Math"] + df["Physics"] + df["English"]
df["Average"] = df["Total"] / 3 
print(df)

# performance analysis
 
# 1.Highest Average
print("Highest Average : " , df["Average"].max())

# 2.Topper 
topper = df[df["Average"] == df["Average"].max()]
print(topper)

# 3.students with Average above 80 
result = df[df["Average"] > 80]
print(result)

# 4.Department wise Average Performance 
result = df.groupby("Department")["Average"].mean()
print(result)

# 5.sort students by average 
result = df.sort_values(by = "Avearge" , ascending = False)
print(result)

