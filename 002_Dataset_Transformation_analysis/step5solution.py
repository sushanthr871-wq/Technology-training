import pandas as pd
import numpy as np
df=pd.read_csv("day02_usage.csv")
print(df.shape)
apps=["Chat","Video","Study","Games"]
table=df[apps].to_numpy()
print(table)
print(table.shape)
sum_app=table.sum(axis=0)
sum_day=table.sum(axis=1)
#print(f"Total time spent on apps: {np.sum(table,axis=0)})
mean_app=np.mean(table,axis=0)
mean_day=np.mean(table,axis=1)

max_app=np.max(table,axis=0)
max_day=np.max(table,axis=1)

min_app=np.min(table,axis=0)
min_day=np.min(table,axis=1)

winners=np.argmax(table,axis=1)
print(f"Apps with the highest usage per day: {winners}")