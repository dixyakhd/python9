
def add(x,y):
    sum=x+y
    print(f"total sum is{add}")
def sub(x,y):
    sub=x-y
    print(f"total sum is{sub}")
def mul(x,y):
    mul=x*y
    print(f"total mul is{mul} ") 
def div(x,y):
    div=x/y
    print(f"total div is{div} ")

menu='''
1.add
2.sub
3.mul
4.div'''
print(menu)
key=int(input("enter your key:"))
x=int(input("enter a first number:"))
y=int(input("enter a second number:"))

if key==1:
    add(x,y)
elif key==2:
    sub(x,y)
elif key==3:
    mul(x,y)
elif key==4:
    div(x,y)

else:
    print("invalid number")


    