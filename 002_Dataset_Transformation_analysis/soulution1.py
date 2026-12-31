import pandas as pd
import numpy as np
df=pd.read_csv('day02_usage.csv')
chat=df["Chat"].to_numpy()
video=df["Video"].to_numpy()
study=df["Study"].to_numpy()
games=df["Games"].to_numpy()
print(chat,video,study,games)

"""chat_sum=df["Chat"].sum()
video_sum=df["Video"].sum()
study_sum=df["Study"].sum()
games_sum=df["Games"].sum()
print(chat_sum,video_sum,study_sum,games_sum)"""

print("Total time spent on apps")
print(chat.sum(),video.sum(),study.sum(),games.sum())
chat_avg=df["Chat"].mean()
video_avg=df["Video"].mean()
study_avg=df["Study"].mean()
games_avg=df["Games"].mean()
print("Average Time Spent on Apps")
print(round(chat_avg,1),round(video_avg,1),round(study_avg,1),round(games_avg,1))
#also chat.mean(),video.mean() etc...
diff=study-games
print(diff)
print(diff.argmax())#index of largest value
print(diff.argmin())#index of minimum value