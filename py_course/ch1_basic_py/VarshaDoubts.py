# Important Programs
# Program 1: Search Key in Dictionary
# Python is case sensetive language

# dictonary = {
#     "a":10,
#     "b":20,
#     "deg": "B.Tech", 
#     "Varsha": "Good girl"
# }

# key = input("Enter a key: ")  # 

# if key in dictonary:
#     print(dictonary[key]) # Output: Good girl
# else:
#     print("Not Found")


# # Program 2: Count Dictionary Elements
# # Python
# d = {
#     "a":1,
#     "b":2,
#     "c":3
# }

# print(len(d))


# arr = ["Varsha", "Avi", "Arti", "Priya", "Ashu"]
# print(len(arr)) # defined

#
# def len(arr):
#     cnt = 0
#     for i in arr:
#         cnt += 1

#     return cnt

# How to call a function 
# First function name 

# print(len(arr))





# # Program 3: Function to Find Maximum of two number 
# # Python
# a = 10, b = 20
# 

# def maximum(a,b):

#     if a>b:
#         return a

#     return b

# print(maximum(90,20))


# Program 4: Factorial Using Function
# Python

# def factorial(n):
#     fact=1
                
#     for i in range(1, n+1):
#         fact *= i

#     return fact

# print(factorial(5))


# # Program 5: Factorial Using Recursion
# # Python
# def fact(n):

#     if n==1:
#         return 1

#     return n*fact(n-1)

# print(fact(5))

# try:
#     print(10/0)
# except Exception as e:
#     print(e)

# age = int(input())

# assert age >= 18
# print("eligible")

# negative me kisi ka salary nahi hota hai 

# salary = -1000

# if salary < 0:
#     raise ValueError("Salary cann't be negative")


try:
    x = 10/0  # error 
except:
    print("Error")
finally:
    print("Executed")
    










# ==============================================================================
# Function 
# def => define, fnx name is show, which in () argument => (name, age)
# show => in english dikhana 

# def show(name, age):
#     print(name, "Is very good person in this world", 19)  # work

# show("Varsha", 19) # Varsha Is very good person in this world 19

# def show(name, age):
#     print(name, age)


# show("Abhinash", 19)  # Abhinash 19


# =====================================================================
# Yaad karne vala chije 



# print() # print
# input() # user se input leta 
# len(kisi bhi chij ka length nikal kar deta)
# list[] # double squre braket
# tuple() #
# dict{}
# arr = [2, 4, 1, 5, 2, 7] # 28
# arr.pop()
# print(arr)
# sum(arr)
# len(arr)
# print(sum(arr)) # 7 

# function banana hai then


# fact 5
# n = 5-1 = 4 
# range(1, 4)