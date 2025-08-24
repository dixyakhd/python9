# import csv
# file=open("demo.csv")
# data=csv.reader(file)
# for i in data:
#     print(i)
# file.close()
import csv

head=["S.N","name","age","gender"]

data = [
    [1, "ram", 23, "M"],
    [2, "shyam", 23, "M"],
    [3, "hari", 23, "M"],
    [4, "sita", 23, "F"],
    [5, "gita", 23, "F"],
    [6, "rita", 23, "F"],
    [7, "nita", 23, "F"],
]

file=open("user.csv","w", newline="")
writer=csv.writer(file)
writer.writerow(head)
writer.writerows(data)

file.close()
