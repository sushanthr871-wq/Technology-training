#chart 1
import pandas as pd
import matplotlib
matplotlib.use('Agg')  
import matplotlib.pyplot as plt
df=pd.read_csv('digital_behaviour.csv')

df["Total_Screen_Time"] = df["Instagram_Minutes"] + df["YouTube_Minutes"] + df['LinkedIn_Minutes'] + df["WhatsApp_Minutes"]
df['Date']=[f"Day {i+1} " for i in range(len(df))]
plt.figure(figsize=(12,6))
plt.bar(df['Date'], df['Total_Screen_Time'], color='blue')
plt.title("My Screen Time by Day")
plt.xlabel("Day")
plt.ylabel("Minutes")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('screen_time_chart1.png')
plt.close()
#chart 2

inst_total=df["Instagram_Minutes"].sum()
yout_total=df["YouTube_Minutes"].sum()
link_total=df["LinkedIn_Minutes"].sum()
wats_total=df["WhatsApp_Minutes"].sum()
apps=["Instagram", "YouTube", "LinkedIn", "WhatsApp"]
total_time=[inst_total, yout_total, link_total, wats_total]
plt.figure(figsize=(12,6))
plt.bar(apps, total_time, color='blue')
plt.title("Total Time by App")
plt.xlabel("App")
plt.ylabel("Minutes")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('screen_time_chart2.png')
plt.close()

#chart 3
df["Total_Screen_Time"] = df["Instagram_Minutes"] + df["YouTube_Minutes"] + df['LinkedIn_Minutes'] + df["WhatsApp_Minutes"]
plt.figure(figsize=(12,6))
plt.plot(df['Date'], df['Total_Screen_Time'], marker='o', color='blue',label='Total Screen Time')
plt.plot(df['Date'], df['Study_Minutes'], marker='o', color='orange', label='Study Time')
plt.title("Study Time vs Screen Time by Day")
plt.xlabel("Day")
plt.ylabel("Minutes")
plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.savefig('screen_time_chart3.png')
plt.close()

#chart 4

plt.figure(figsize=(8,8))
plt.pie(total_time, labels=apps, autopct='%1.1f%%', startangle=90)
plt.title("Total Time by App")
plt.tight_layout()
plt.savefig('screen_time_chart4.png')
plt.close()