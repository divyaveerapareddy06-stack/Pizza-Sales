import pandas as pd
import numpy as np
data=pd.read_csv("pizza_sales.csv")
df=pd.DataFrame(data)
print(df)
print(df.head())
print(df.tail())
print(df.info())
print(df.describe())
print(df.dtypes)
print(df.isnull().sum())
df["Order Time"]=pd.to_datetime(df["Order Time"])
df["Delivery Time"]=pd.to_datetime(df["Delivery Time"])
month_order=["January","February","March","April","May","June","July","August","September","October","November","December"]
print(df["Order Time"].dtypes)
df.drop(columns="Topping Density",inplace=True)
df.drop(columns="Order Month",inplace=True)
print(df.columns)
df["Month"]=df["Order Time"].dt.month_name()
df["Month"]=df["Month"].str.strip().str.capitalize()
df["Month"]=pd.Categorical(df["Month"],categories=month_order,ordered=True)
df.sort_values(by="Month",ascending=True,inplace=True)
df["Pizza Size"]=df["Pizza Size"].map({"Medium":"M","Large":"L","Small":"S","XL":"XL"})
print(df["Pizza Size"])
df["Pizza Type"].map({"Vegan":"Veg"})
print(df["Pizza Type"])
df.rename(columns={"Delay (min)":"Actual Duration (min)"},inplace=True)
print(df.columns)
def funcc(row):
    if row["Actual Duration (min)"]>row["Estimated Duration (min)"]:
        return "True"
    else:
        return "False"
df["Is Delayed"]=df.apply(funcc,axis=1)
print(df["Is Delayed"])
df["Delivery Efficiency (min/km)"]=df["Delivery Efficiency (min/km)"].round(2)
print(df["Delivery Efficiency (min/km)"])
df["Delivery Day"]=df["Order Time"].dt.day_name()
print(df["Delivery Day"])
def func2(x):
    if (x=="Saturday") or (x=="Sunday"):
        return "TRUE"
    else:
        return "FALSE"
df["Is Weekend"]=df["Delivery Day"].apply(func2)
print(df["Is Weekend"].value_counts())
arr=df[["Estimated Duration (min)","Actual Duration (min)"]].to_numpy()
mean_average=np.mean(arr,axis=0)
print(mean_average)
print(np.max(arr,axis=0))
print(np.min(arr,axis=0))
print(np.mean(arr,axis=0))
print(df["Payment Category"].value_counts())
print(df["Pizza Type"].value_counts())
print(df["Location"].value_counts())
grouped=df.groupby("Location")["Delivery Time"].mean()
print(grouped)
grouped2=df.groupby("Payment Category")["Actual Duration (min)"].mean()
print(grouped2)
print(df["Restaurant Name"].value_counts())
pivoted=df.pivot_table(index="Pizza Type",columns="Pizza Size",values="Delivery Time",aggfunc="mean")
print(pivoted)
df["Delay"]=df["Actual Duration (min)"]-df["Estimated Duration (min)"]
df.to_csv("Pizza_Sales_final.csv",index=False)
