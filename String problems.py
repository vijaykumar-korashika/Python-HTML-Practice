
'''Find The duplicate Value in a String '''


# method-1

Data="programming"
# g1=[]
# for i in Data:
#     if i not in g1 and Data.count(i)>1:
#         # print(i,":",Data.count(i))
#         g1.append(i)
# print(g1)


'''Method-2'''
# T1={}
# for k in Data:
#     if k in T1:
#         T1[k]+=1
#     else:
#         T1[k]=1
# print("Duplicate characters")
# for k,v in T1.items():
#     if v>1:
#         print(k,":",v)


'''Remove Duplicates from a list'''

r1=[1,2,3,4,2,3,6,7]
# r2=[]
# for j in r1:
#     if j not in r2:
#         r2.append(j)
# print(r2)


'''using typecasting '''

# r2=set(r1)
# print(list(r2))


'''Find The second Largest element In a list'''

T1=[10,20,30,40]
Largest_num=0
second_largest=0

'''Largest Number In a List'''

# for i in T1:
#     if i>Largest_num:
#         Largest_num=i
# print(Largest_num)
        

# for k in T1:
#     if k > Largest_num:
#         second_largest=Largest_num
#         Largest_num=k
#     elif k > second_largest and k != Largest_num:
#         second_largest=k
# print(second_largest)
            

    
