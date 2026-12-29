import numpy as np
import csv
with open("digital_behaviour.csv","r",encoding="utf-8") as f:
    reader=csv.DictReader(f)
    min_spent=[]
    min_study=[]
    for row in reader:
        min_spent.append(int(row["Instagram_Minutes"]))
        min_study.append(int(row["Study_Minutes"]))
    min_spent=min_spent[:7]
    min_study=min_study[:7]
insta=np.array(min_spent)
study=np.array(min_study)
total1=np.sum(insta)
avg1=insta.mean()
max1=insta.max()
min1=insta.min()
days1=len(insta)
total2=study.sum()
avg2=study.mean()
max2=study.max()
min2=study.min()
days2=len(study)
print(f"Total : {total1},avg : {avg1},min : {min1},max : {max1},days : {days1}")
print(insta[0::2])
hours1=insta/60
hours2=study/60
hours1r=hours1.round(2)
hours2r=hours2.round(2)
print(f"instahours : {hours1r},study hours: {hours2r}")
print(hours1r-hours2r)

import pandas as pd
df = pd.read_csv("digital_behaviour.csv")
print(df.head())
print(df.tail())
print(list(df.columns))
print(df.shape)
print(df.describe())
print(df["Instagram_Minutes"].sum())
print(df[["Instagram_Minutes","Study_Minutes"]])
print(round(df["Study_Minutes"].mean(),2))
print(df["YouTube_Minutes"].max())
print(df[df["Instagram_Minutes"]>100])
print(df[df["Study_Minutes"]>180])
days=df[(df["Instagram_Minutes"]>100) & (df["Study_Minutes"]<100)]
print(days)
highest=df.sort_values("Study_Minutes",ascending=False).head(10)
df["Total_Screen_Time"]=(df["Instagram_Minutes"]+df["Study_Minutes"]+df["YouTube_Minutes"])
df["Screen_Hours"]=(df["Total_Screen_Time"]/60).round(2)
df["Digital_Balance"]=(df["Study_Minutes"]/df["Total_Screen_Time"]).round(2)
df["Day_Type"]="Normal"
df.loc[df["Total_Screen_Time"] > 300, "Day_Type"] = "Heavy"
print(df["Day_Type"].value_counts())

app_tot={
"insta":df["Instagram_Minutes"].sum(),
"whatsapp":df["WhatsApp_Minutes"].sum(),
"youtube":df["YouTube_Minutes"].sum(),
"Linkedin":df["LinkedIn_Minutes"].sum()
}

max_timeapp=max(app_tot,key=app_tot.get)

heavyday_st=df.loc[df["Total_Screen_Time"].idxmax(),"Study_Minutes"]

avg_db=df["Digital_Balance"].mean()

df["study_ratio"]=df["Study_Minutes"]/df["Total_Screen_Time"]
best_sd=df.loc[df["study_ratio"].idxmax()]

count_hd=(df["Day_Type"]=="Heavy").sum()

#df.to_csv("finalreports/my_analysis.csv", index=False)