import matplotlib as mplot
import matplotlib.pyplot as plt
import pandas as pd
mplot.use("Agg")
df = pd.read_csv("digitalbehaviour/digital_behaviour.csv")
df["Total_Screen_Time"]=(df["Instagram_Minutes"]+df["Study_Minutes"]+df["YouTube_Minutes"])
df["Day_label"]=[f"Day {i+1}"for i in range(len(df))]
plt.figure(figsize=(12,6))
plt.bar(df["Day_label"],df["Total_Screen_Time"],color="skyblue")
plt.title("Total screen time per day")
plt.xlabel("Days")
plt.ylabel("Total screen time(minutes)")
plt.savefig("charts/diag.png")
plt.xticks(rotation=45)
plt.tight_layout()
plt.close()



#part-c
app_tot={
"insta":df["Instagram_Minutes"].sum(),
"whatsapp":df["WhatsApp_Minutes"].sum(),
"youtube":df["YouTube_Minutes"].sum(),
"Linkedin":df["LinkedIn_Minutes"].sum()
}

plt.figure(figsize=(12,6))

plt.bar(app_tot.keys(),app_tot.values())
plt.title("Total Time by App")
plt.xlabel("app")
plt.ylabel("total time")
plt.savefig("charts/totaltimebyapp.png")
plt.xticks(rotation=45)
plt.tight_layout()
plt.close()


#part-d
plt.figure()
plt.plot(df["Day_label"],df["Study_Minutes"],marker="o",label="study",color="b")
plt.plot(df["Day_label"],df["Total_Screen_Time"],marker="o",label="total time",color="b")
legend=plt.legend(loc="upper left")
plt.title("Study versus screen")
plt.xlabel("days")
plt.ylabel("minutes")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/studyvsscreen.png")
plt.close()


#part-e

plt.figure()
plt.pie(app_tot.values(),labels=app_tot.keys(),autopct="%1.1f%%",startangle=90)
plt.title("screentime")
plt.tight_layout()
plt.savefig("charts/screenpie.png")
plt.close()

