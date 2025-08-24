import csv

with open("user.csv") as f:
    reader=csv.reader(f)
    next(reader)
    for row in reader:
        name=row[1]
        age=int(row[2])
        if age<=18:
            print(name,age)


#find age<=18 name and age only