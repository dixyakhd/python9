# file=open("demo.txt","r")
# content=file.read()
# print(content)
# file.close()

file=open("todo.txt","w")

for task in range(5):
    task=input("enter a task")
    status=input("enter status done or not done")
    file.write(task + "|" + status + "\n")
print("file is created successfully")
file.close()

file=open("todo.txt","r")
content=file.read()
print(content)