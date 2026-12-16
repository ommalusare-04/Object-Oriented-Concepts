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

# Basic operations on DataFrame
# 1.Add a new column
print("Adding a new column")
df["Total"]=df["python"]+df["DSA"]+df["DBMS"]+df["NT"]
print(df)
print(df.shape)

# 2 calculate average
print()
print("average ")
df["average"]=df[["python","DSA","DBMS","NT"]].mean(axis=1)
print(df)

# 3 Rename a column
print()
print("rename a column")
df.rename(columns={"DBMS":"ADBMS"},inplace=True)
print(df)

# 4.delete a column
print()
print("drop a column")
df.drop(columns=["average"],inplace=True)
print(df)


