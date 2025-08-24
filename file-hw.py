file = open("demo.txt", "r")
male = open("male.txt", "w")
female = open("female.txt", "w")
content = file.readlines()

for person in content:
    if person[-2] == "M":
        male.write(person)
    else:
        female.write(person)

file.close()



