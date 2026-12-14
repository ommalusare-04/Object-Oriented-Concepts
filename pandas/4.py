import pandas as pd
data={
    "python":[78,82,72,86],
    "DSA":[65,70,72,75],
    "DBMS":[88,92,85,74],
    "NT":[35,55,42,63]
}
df=pd.DataFrame(data)
# print(df)
print(df.shape)
print(df.columns)
print(df.index)
print(df.size)
print(df.dtypes)