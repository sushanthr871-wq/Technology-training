import numpy as np
import pandas as pd
import matplotlib.pyplot as plt 

#numpy

df=pd.read_csv("placement_readiness.csv")
Python=df["Python_Score"].to_numpy()
sql=df["SQL_Score"].to_numpy()
aptitude=df["Aptitude_Score"].to_numpy()
communication=df["Communication_Score"].to_numpy()
print(f"Average Python Score: {round(Python.mean(),1)}")
print(f"Average SQL Score: {round(sql.mean(),1)}")
print(f"Average Aptitude Score: {round(aptitude.mean(),1)}")
print(f"Average Communication Score: {round(communication.mean(),1)}")
print(f"Highest aptitude score: {aptitude.max()}")
print(f"Lowest aptitude score: {aptitude.min()}")
comm_70=communication>70
print(f"Number of students with communication score > 70: {comm_70.sum()}")
#comm_70=communication[communication>70]
#print(f"Number of students with communication score > 70: {len(comm_70)}")
skill_scores=np.column_stack([Python,sql,aptitude,communication])
best=skill_scores.max(axis=1)
worst=skill_scores.min(axis=1)
skill_gap=best-worst
print(f"skill gap: {skill_gap}")

#pandas

print(df.head())
print(df.shape)
print(df.columns)
print(df.describe())
python_70=df[df["Python_Score"]>70]
print(f"Number of students with python score > 70: {len(python_70)}")
aptitude_sort=df.sort_values(by="Aptitude_Score",ascending=False)
print(f"Students based on aptitude score:\n{aptitude_sort}")
python_sort=df.sort_values(by="Python_Score",ascending=False)
print(f"Top 10 students based on python score:\n{python_sort.head(10)}")
strongpython_weakcommunication=df[(df["Python_Score"]>70) & (df["Communication_Score"]<50)]
print(f"Students with strong python and weak communication:\n{strongpython_weakcommunication}")

#create new Knowledge

df["Total_Score"]=df["Python_Score"]+df["SQL_Score"]+df["Aptitude_Score"]+df["Communication_Score"]

df["Average_Score"]=df["Total_Score"]/4

df["weakest_skill"]=df[["Python_Score","SQL_Score","Aptitude_Score","Communication_Score"]].min(axis=1)

df["readiness_score"]=(df["Average_Score"]+2*df["Projects_Completed"]+df["Mock_Interviews_Attended"]).clip(upper=100)

print(df["weakest_skill"])

#classification

conditions=[
    df["readiness_score"]>=75,
    df["readiness_score"]>=60
]
choice=[
    "Ready",
    "Almost Ready"
]
df["classification"]=np.select(conditions, choice,default="Needs Work")

print(df["classification"])

print(df["classification"].value_counts()) 
largest_band=df["classification"].value_counts().idxmax()

print(f"Largest band: {largest_band}")

#charts

avg=[
    df["Python_Score"].mean(),
    df["SQL_Score"].mean(),
    df["Aptitude_Score"].mean(),
    df["Communication_Score"].mean()
]
names=[
    "python",
    "sql",
    "aptitude",
    "communication"
]

plt.figure(figsize=(10,5))
plt.bar(names,avg)
plt.title("Average Scores")
plt.xlabel("skills")
plt.ylabel("Average Score")
plt.tight_layout()
plt.savefig("average_scores.png")
plt.close()

band_counts=df["classification"].value_counts()
plt.figure(figsize=(10,5))
plt.bar(band_counts.index,band_counts.values)
plt.title("Student readiness classification")
plt.xlabel("Classification")
plt.ylabel("Number of Students")
plt.tight_layout()
plt.savefig("student_readiness_classification.png")
plt.close()

branch_readiness=df.groupby("Branch")["readiness_score"].mean()
plt.figure(figsize=(10,5))
plt.bar(branch_readiness.index,branch_readiness.values)
plt.title("Average Readiness Score by Branch")
plt.xlabel("Branch")
plt.ylabel("Average Readiness Score")
plt.tight_layout()
plt.savefig("branch_readiness.png")
plt.close()

#save results to csv

df.to_csv("solution.csv",index=False)
    