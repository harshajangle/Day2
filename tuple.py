# mytuple=("Dipali","Harsha","Rahul","sandip","ankush","rajesh",23,3,15,77,"sandip")
# print(mytuple)
# print(type(mytuple))

# mytuple[2]="sunil"
# print(mytuple)

# init_tuple=()
# print(init_tuple.__len__())

# init_tuple_a='a','b'
# init_tuple_b=('a','b')
# print(init_tuple_a==init_tuple_b)
# print(id(init_tuple_a))
# print(id(init_tuple_b))

# init_tuple_a='1','2'
# init_tuple_b=('3','4')
# print(init_tuple_a + init_tuple_b)

# init_tuple=('python',)*3
# print(type(init_tuple))

# init_tuple=(1,)*3
# init_tuple[0]=2
# print(init_tuple)

# init_tuple=((1,2),)*7
# print(len(init_tuple[3:8]))

# names=[4,2,5,6,8,2]
# for i in names:
#     print(i)

# A=[4,0,2,5,0,1]
# for i in A:
#     if i==0:
#         A.remove(i)
#         A.append(i)
# print(A)

# A=[1,2,2,3,4,4,5]
# newlist=[]
# for i in A:
#     if i not in newlist:
#         newlist.append(i)
#         print(newlist)

#sample input:[1,2,3],[2,3,4],[3,4,5]
# A=[1,2,3]
# B=[2,3,4]
# C=[3,4,5]
# for i in A:
#     if i in B and i in C:
#         print(i)

# n = int(input())  # size of array
# arr = list(map(int, input().split()))


# n=int(input("enter size of array"))
# arr=[]
# for i in range(n):
#     val=int(input("enter the value of array:"))
#     arr.append(val)
#     sum=0
# print(arr)
# for i in range(n):
#     if i+1 in range(n):
#         sum+=abs(arr[i]-arr[i+1])
# print(sum)


# for i in range(1,5):
#     if i==3:
#         continue
#     print(i)

# for i,j in zip(range(1,6),range(5,0,-1)):
#     if i==3:
#         continue
#     print(i," ",j)

# a="harsha*is*a*good*programmer"      
# a=a.replace("*","")
# output="****"+a.lower()
# print(output)

# name='prashant*is*a*good*programmer'
# newname=''
# val=''
# for i in name:
#     if i !='*':
#         newname+=i
#     else:
#         val+=i
# print(newname)
# print(str(val+newname))

# a=50
# b=30
# c=20
# d=10
# print((a+b)*c/d)
# print((a-b)*c/d)
# print(a+(b*c)/d)

# x=['A','B','C']
# y=['A','B','C']
# z=[1,2,3,4]
# print(x==y)
# print(x==z)
# print(x!=z)

# def check_anagram(str1,str2):
#     str1=str1.replace(" ","").lower()
#     str2=str2.replace(" ","").lower()
    
#     if sorted(str1)==sorted(str2):
#         return "anagram "
#     else:
#         return "not anagram"
    
#     s1=input("enter first string:")
#     s2=input("enter second string:") 
#     print(check_anagram(s1,s2))
    
# str1="listen"
# str2="silent"
# if sorted(str1)==sorted(str2):
#         print("anagram ")
# else:
#         print("not anagram ")
        

# str1="this is my sentence"
# count =1
# for i in str1:
#     if i == " ":
#         count +=1
# print(count)

def product_except_self(nums):
    n = len(nums)
    
    result = [1] * n
    
    left = 1
    for i in range(n):
        result[i] = left
        left *= nums[i]
    
    right = 1
    for i in range(n-1, -1, -1):
        result[i] *= right
        right *= nums[i]
    
    return result

arr = [1, 2, 3, 4]
print(product_except_self(arr))