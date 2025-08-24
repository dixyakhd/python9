heading="Welcome to XYZ cafe"
print(heading)

menu='''
----Menu-----
1.Tea Rs.30
2.Coffee Rs.50
3.Burger Rs.60'''

user=input("Enter your name: ")
pas=input("Enter your password:")

if user=="Diksha" and pas=="123":
    print(menu)
    order=input("Enter your order:")
    qty=int(input("Enter the quantity:"))
    if order=="1":
        print("You ordered a tea")
        print(qty*30)
    elif order=="2":
        print("You ordered a coffee")
        print(qty*50)
    else:
        print("You ordered a Burger")
        print(qty*60)