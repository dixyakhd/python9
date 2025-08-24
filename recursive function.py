# n= int(input("enter a number:"))
# def sky(n):
#     if n==1:
#         return(1)
#     else:
#         print(n*sky (n-1))
    
# print(sky(n))


def febonacci(n):
    if n<=1:
        return n
    else:
        return febonacci(n-1)+febonacci(n-2)
for x in range(1,11,1):
    print(febonacci(x))
    
# 0 1 1 2 3 5 8 13 21 34

