# i=1
# count=1
# while (i<3):
#     j=2
#     while (j<3):
#         if ((i**j)<10):
#             count=count+1
#         j=j+2
#     i=i+2
# print(count)


# for i in range(1,3):
#     for j in range(1,3):
#         print(i)
    
# k=3
# while k<5:
#     l=3
#     while l<4:
#         print(k)
#         l=l+1
#     k=k+1



# for j in range(2,4):
#     print("ouuter",j)
#     for k in range(1,j):
#         print("inner",k)



'''using for loop with ascii'''

# num1="a"
# num2="A"

# for i in range(2,len(num1)):
#     print("hello")
#     for j in range(0,len(num2)):
#         print("programmers")
# print("DONE")



'''for loop string reapting nested with for alsoo'''

# for i in range(1,4):
#     for j in range(2,4):
#         print("happy")
    # print("coding")
    
    
# data="prasad Rao"
# f1=""
# for i in data:
#     f1=i+f1
# print(f1)


# data=12345
# f1=""
# for i in str(data):
#     f1=i+f1
# print(str(f1))


'''using of String Reverse and integer Numbers also'''

# K1=input("Enter The Name:")

# store=""
# for i in str(K1):
#     store=i+str(store)
# print(store)



''' Using of decorator and modify the function '''

# def my_decorator(func):
#     def wrapper():
#         print("Something before the function runs.")
#         func()
#         print("Something after the function runs.")
#     return wrapper

# @my_decorator
# def say_hello():
#     print("Hello!")

# say_hello()



'''using aythentication of Login functions'''

# def Logined_profile(func):
#     def M1():
#         is_logined=True 
#         # is_logined=False
        
#         if is_logined:
#             func()
#         else:
#             print("Please Login First")
#     return M1

# @Logined_profile
# def vi():
#     print("Welcome to your Profile>>>")
# vi()



# N=int(input("Enter the Number:"))
# for i in range(N):
#     for j in range(0,i):
#         print(i,end=" ")
    # print() 
    
    
# print("somaraju")  
# print(8788) 
# print(True)
# print(5+2)

# print("5"+"2")
#print(155+44)

