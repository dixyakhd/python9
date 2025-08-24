# products=[
#     {
#         "id":1,
#         "name":"Dell xps 13",
#         "price":1000,
#         "category":["electronics","laptop"],
#         "rating":4.5,
#         "quantity":10

#     },
#     {
#         "id":2,
#         "name":"oppo",
#         "price":500,
#         "category":["electronics","mobile"],
#         "rating":4.5,
#         "quantity":5

#     },
#     {
#         "id":3,
#         "name":"headphone",
#         "price":1000,
#         "category":["del","Apple"],
#         "rating":4.5,
#         "quantity":5

#     },
#     {
#         "id":4,
#         "name":"RAM 8GB",
#         "price":230,
#         "category":["electronics","laptop"],
#         "rating":3.9,
#         "quantity":3

#     },
#     {
#         "id":5,
#         "name":"football",
#         "price":50,
#         "category":["football","basketball"],
#         "rating":4.9,
#         "quantity":17
#     }
# ]

# operation_key='''
# operation key:
# 1.add to wishlist
# 2.remove from wishlist
# 3.show wishlist
# 4.show products
# '''

# def showProducts():
#     for product in products:
#         print(f"id:{product['id']}")
#         print(f"name:{product['name']}")
#         print(f"price:{product['price']}")
#         print(f"category:{product['category']}")
#         print(f"rating:{product['rating']}")
#         print(f"quantity:{product['quantity']}")
#         print("\n")


# def addToWishlist():
#     wishlist=[]
#     showProducts()
#     product_id = int(input("Enter a product id: "))
#     for product in products:
#         if product['id']==product_id:
#             wishlist.append(product)
#             print("product added to wishlist")
#             break

#     print(operation_key)
#     key=int(input("enter your key"))
#     if key==1:
#         addtowishlist()
#     elif key==2:
#         print("removefromwishlist")
#     elif key==3:
#         print("show wishlist")
#     elif key==4:
#         showwishlist
#     else:
#         print("invalid")





    




