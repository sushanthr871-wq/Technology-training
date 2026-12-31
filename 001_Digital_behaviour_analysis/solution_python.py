import csv
APP="Instagram"
min_spent=[]   #last 7 days
with open("digital_behaviour.csv","r",encoding="utf-8",newline="") as file:
    reader=csv.DictReader(file)
    for row in reader:
        min_spent.append(int(row["Instagram_Minutes"]))
min_spent=min_spent[:7]
total=sum(min_spent)
avg=total/len(min_spent)
high=max(min_spent)
low=min(min_spent)
count=0;
for i in min_spent:
    if i>avg:
        count+=1
print(f"App: {APP}, Total Minutes: {total}, Average Minutes: {avg}, Highest Minutes: {high}, Lowest Minutes: {low}, Above Average Days: {count}")