import pandas as pd

df = pd.read_csv("sales.csv")

df["Revenue"] = df["Quantity"] * df["Price"]

print(df)

df.groupby("Product")["Revenue"].sum().plot(kind="bar",title="new") #bar chart



import numpy as np
s = np.array(["sam", "dev", "raje", "tamvi"])
marks = np.array([
    [78, 88, 58, 99],
    [55, 84, 75, 25],
    [58, 85, 78, 85],
    [66, 98, 78, 36]
])

subject = ["Dsa", "Python", "c", "dbms"]

print(marks)
print(subject)

vg = marks.mean(axis=0)
savg = marks.mean(axis=1)

print("Subject-wise average:", vg)
print("Student-wise average:", savg)



plt.plot(
    subject,
    vg,
    color="blue",
    marker="*",
    linestyle="-",
    linewidth=2,
    markersize=8,
    

)
plt.title("sub wise average")
plt.xlabel("subject")
plt.ylabel("Averge")

plt.ylim(0,100)
plt.grid(True)
plt.show()
