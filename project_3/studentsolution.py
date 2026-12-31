import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")  
import matplotlib.pyplot as plt

attendance_cutoff = 75
Min_pass_mark = 40
df=pd.read_csv("student_records.csv")
print(df.shape)
print(df.head(5))
c1=df[(df["Attendance"]<75) & (df["Marks"]>60) & (df["Backlogs"]==0)]
print(c1)
def status(Marks):
    if(Marks>=75):
        return "Distinction"
    elif(Marks>=40):
        return "Pass"
    else:
        return "Fail"

df["status"]=df["Marks"].apply(status)
print(df.head())

proportions=df["status"].value_counts(normalize=True)
print(proportions)

total_students=len(df)
print(f"Total students: {total_students}")
distinction_count=(df["status"]=="Distinction").sum()
pass_count=(df["status"]=="Pass").sum()
fail_count=(df["status"]=="Fail").sum()
print(f"Distinction: {distinction_count}, Pass: {pass_count}, Fail: {fail_count}")

for _,product in df.iterrows():
    print(f"RollNo: {product['RollNo']}, Name: {product['Name']}, Marks: {product['Marks']}, Status: {product['status']}")
