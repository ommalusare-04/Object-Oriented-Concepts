import pandas as pd
data={
    "name":["Neha","Rohit","Swara","Reva"],
    "python":[78,82,72,86],
    "DSA":[65,70,72,75],
    "DBMS":[88,92,85,74],
    "NT":[35,55,42,63]
}
df=pd.DataFrame(data)
print(df)


# select 1 row from dataframe
print(df.loc[0])

# select multiple rows from dataframe
print(df.loc[0:3])
