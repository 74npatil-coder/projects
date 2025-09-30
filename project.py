# import numpy as np
# arr=np.array([23,43,54,65,76,87,98,78,67,56])
# mean=np.mean(arr)
# sd=np.std(arr)
# median=np.median(arr)
# var=np.var(arr)
# max=np.max(arr)
# min=np.min(arr)
# print(f'mean {mean}')
# print(f'sd {sd}')
# print(f'median {median}')
# print(f'var {var}')
# print(f'max {max}')
# print(f'min {min}')
# import pandas as pd
# df=pd.read_csv(r"C:\Users\u1\Desktop\projects\conditional statement\new data.csv")
# print("student score")
# print(df)
# df["Average"]=df[["Math","Science","English"]].mean(axis=1)
# print("Average scores")
# print(df[["Name","Average"]])
# toper=df.loc[df["Average"].idxmax()]
# print(f"\nTop student : {toper["Name"]} with score {toper["Average"]}")

import pandas as pd
df=pd.read_csv(r"C:\Users\u1\Desktop\projects\conditional statement\new data.csv")
print("student score")
print(df)
df["Average"]=df[["Math","Science","English"]].mean(axis=1)
print("Average score")
print(df[["Name","Average"]])
toper=df.loc[df["Average"].idxmax()]
print(f"toper student:{toper["Name"]} witrh score {toper["Average"]}")