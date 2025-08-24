#file handaling=read,write,open,close,update
#open()=open a file or create a new file r=read,w=wite,a=append
# file=open("demo.txt","w")
# file.write("hello world")
# print("file is created successfully")
# file.close()

file=open("demo.txt", "w")
for name in range(5):
    name=input("'enter your friend name")
    file.write(name + "\n")
file.close()
