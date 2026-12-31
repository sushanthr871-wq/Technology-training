import numpy as np
import csv

min_insta=[]
min_study=[]
with open("digital_behaviour.csv","r",encoding="utf-8",newline="") as file:
    reader=csv.DictReader(file)
    for row in reader:
        min_insta.append(int(row["Instagram_Minutes"]))
        min_study.append(int(row["Study_Minutes"]))
min_insta=min_insta[0:7]
min_study=min_study[0:7]

instagram=np.array(min_insta)
study=np.array(min_study)
print(instagram,study)
#total=np.sum(instagram)
total_insta=instagram.sum()#because instagram is a object
avg_insta=instagram.mean()
max_insta=instagram.max()
mini_insta=instagram.min()
days_insta=len(instagram)
print("INSTAGRAM")
print(f"Total:{total_insta},Average:{avg_insta},Maximum:{max_insta},Minimum:{mini_insta},Days:{days_insta}")
print(instagram[0],instagram[-1],instagram[2],instagram[:3],instagram[::2],instagram[-3:])
#greater=[val for val in instagram if val>100] in python list comprehension
greater=instagram>100
print(greater)
count=np.sum(greater)
print(count)#no of days > 100
greater=instagram[instagram>avg_insta]#the days which are >100
print(greater)

hours_insta=instagram/60

#hours_insta=hours_insta.round(2)

hours_insta=np.round(hours_insta, 2)
print(hours_insta)
diff_insta=instagram-study
print(diff_insta)

total_study=study.sum()
avg_study=study.mean()
max_study=study.max()
mini_study=study.min()
days_study=len(study)
print("STUDY TIME")
print(f"Total:{total_study},Average:{avg_study},Maximum:{max_study},Minimum:{mini_study},Days:{days_study}")
print(study[0],study[-1],study[2],study[:3],study[::2],study[-3:])

greater_study=study>100
count_study=np.sum(greater_study)
print(count_study)

hours_study=study/60
hours_study=np.round(hours_study,2)
print(hours_study)
diff_study=study-instagram
print(diff_study)