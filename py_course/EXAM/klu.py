# The os module in python provides dunction to intract with the operating system 
import os 

# print(os.getcwd()) # Return the current directry of the program example 

# os.listdir(path)

# my_dict = {"Name": "Abhinash", "Age": 20}
# print(my_dict["id"]) # keyError => the key 'id' does not exist in the dictonary so python raise a keyError when trying to access it 

import matplotlib.pyplot as plt

# x = [1,2,3,4]
# y = [2,4,6,8]

# plt.plot(x,y)
# This will produce a straight line graph where 
# x-axis = [1,2,3,4] ans y-axix = [2,4,6,8]
# y = 2x (linear graph)

import numpy as np

# a = np.array([1,2,3,4])
# b = np.array([4,6,8,10])

# result = a * b
# print(result) # [4,12,24,40]

import pandas as pd

# d = {"Name": ["Jackson", "Jill"], "Age": [25,30]}
# df = pd.DataFrame(d)

# print(df)

import math

# num = 16

# print("Squre root: ", math.sqrt(num))
# print("Power: ", num**2)

import sys

# print("Python version", sys.version)


import mathUtils as m

# print(m.add(10, 5))
# print(m.sub(10, 5))


# Library dictonary program 
library = {
    "BookId": [1400, 2457, 1220],
    "Title": ["Python", "DS", "Algo"], 
    "Price": [500, 600, 900]
}

# Display
# for i in range(len(library["BookId"])):
#     print(library["BookId"][i], library["Title"][i], library["Price"][i])


# output
# 1400 Python 500
# 2457 DS 600
# 1220 Algo 900


import pandas as pd

# data = {
#     "Name": ["Padmini", "Anita", "Suresh", "Meena", "Kiran"], 
#     "Attendance":[82, 74, 90, 68, 76]
# }

# df = pd.DataFrame(data)

# df.to_csv("attendance.csv", index=False)

# # Read file
# df2 = pd.read_csv("attendance.csv")
# print(df2)

# class Gadget: 
#     def power_on(self):
#         print("Gadget is powering on")

# class SmartWatch(Gadget):
#     def power_on(self):
#         print("SmartWatch is starting")

# obj = SmartWatch()
# obj.power_on()

# class BankAccount:
#     def __init__(self):
#         self.balance = 0

#     def deposite(self, amount):
#         self.balance += amount

#     def withDraw(self, amount):
#         if amount > 5000:
#             print("Cannot withdoaw more than limit")
#         elif amount > self.balance:
#             print("insufficient balance")
#         else:
#             self.balance -= amount

#     def get_balance(self):
#         print("Balance: ", self.balance)

# acc = BankAccount()
# acc.deposite(60000)
# acc.withDraw(500)
# acc.get_balance()

# import numpy as np

# arr = np.array([5, 10, 15, 20, 25, 30, 35, 40])

# print("Sum: ", np.sum(arr))
# print("Average: ", np.mean(arr))
# print("Minimum: ", np.min(arr))
# print("Maximum: ", np.max(arr))

# print("First element: ", arr[0])
# print("last Elemet: ", arr[-1])
# print("Index 2 to 4: ", arr[2:5])

# import matplotlib.pyplot as plt

# days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
# visitors = [50, 60, 45, 90, 96, 45, 78]

# plt.plot(days, visitors)

# plt.title("Visitors per Day")
# plt.xlabel("Days")
# plt.ylabel("Visitors")

# plt.show()

# import numpy as np

# arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])

# print("First element:", arr[0])
# print("Last element: ", arr[-1])
# print("Element at index 5: ", arr[5])


# 5 + 2 * 3 ** 2 // 4
#1. 3**2 = 9
#2. 9*2 = 18
#3. 18//4 = 4 (floor division)
#4. 5+4 = 9


# print(5 + 2 * 3 ** 2 // 4)

# for i in range(3):
#     if i == 1:
#         pass

#     else:
#         print(i) # 0, 2

# s = "ENGINEERING"

# res = ""

# for i in range(len(s)):
#     if i%2 == 1:
#         res += "#"
#     else:
#         res += s[i]
    
# print(res) E#G#N#E#I#G

# nums = [1, 2, 3, 4]

# result = list(map(lambda x: x+5, nums))
# # print(result) [6, 7, 8, 9]


# def student(name, age):
#     print(name, age)

# student(age=20, name="Abhinash")

# salaries = [100000, "NA", 432000, "", 456600]

# total = 0

# for salary in salaries:
#     worng = ["NA", ""]
#     # if salary == "NA" or salary == "":
#     #     continue
#     if salary in worng:
#         continue

#     else:
#         total += salary

# print("total Salary: ", total)

# sentance = "Life is a journy not the destination"

# stopwords = ["is", "a", "the"]

# words = sentance.split()

# result = []

# for word in words:
#     if word not in stopwords:
#         result.append(word)

# print(" ".join(result))
import string

# def count_chars(s):
#     vowels = "aeiouAEIOU"

#     v = 0
#     c = 0

#     for ch in s:

#         if ch.isalpha():

#             if ch in vowels:
#                 v += 1
#             else:
#                 c += 1

#     return {"Vowels: ": v, "Consonants: ": c}

# text = "Python"
# print(count_chars(text))

# numbers = (10,20,30,40,50)

# print("Sum = ", sum(numbers))
# print("Maximum = ", max(numbers))
# print("Minimum = ", min(numbers))


# vehicle = input("Enter vehilce type: ")
# hours = int(input("Enter hours parked: "))

# if vehicle == "Car":
#     fee = hours * 20

# elif vehicle == "Bike":
#     fee = hours * 10

# elif vehicle == "Bus":
#     fee = hours * 50

# else:
#     fee = None
#     print("Invalid vehice type entered")

# if fee is not None:
#     print("Parking Fee = ", fee)

# log = "2025-04-15,ERROR,User authentication failed"

# # Split fields
# fields = log.split(",")

# # Store in list
# print("List:", fields)

# # Join using |
# new_log = "|".join(fields)

# print("Reconstructed:", new_log)

# # f-string
# print(f"Date: {fields[0]}")
# print(f"Level: {fields[1]}")
# print(f"Message: {fields[2]}")

# s = "Python Is Fun, And Easy!"

# # Remove punctuation

# for ch in ",!?":
#     s = s.replace(ch, "")

# # Convert uppercase to lowercase
# cleaned = s.lower()

# upper = 0
# lower = 0
# spaces = 0

# for ch in s:

#     if ch.isupper():
#         upper += 1

#     elif ch.islower():
#         lower += 1

#     elif ch == " ":
#         spaces += 1

# print("Cleance String", cleaned)
# print("Uppercase Letters: ", upper)
# print("Lowercase Letter: ", lower)
# print("Space: ", spaces)


# marks = []

# for i in range(5):

#     while True:

#         value = input(f"Enter marks for Question {i+1}: ")

#         if value == "":
#             print("Invalid Input")
#             continue

#         if not value.isdigit():
#             print("Invalid Input")
#             continue

#         value = int(value)

#         if value < 0 or value > 10:
#             print("Invalid Input")
#             continue

#         marks.append(value)
#         break

# total = sum(marks)
# average = total / 5

# print("Marks:", marks)
# print("Total:", total)
# print("Average:", average)

# def sum_even(numbers):

#     total = 0

#     for n in numbers:
#         if n % 2 == 0:
#             total += n

#     return total

# nums = [1, 2, 3, 4, 5, 6]
# print("Sum of even numbers: ", sum_even(nums))

# class Vehicle:

#     def __init__(self, vehicle_no, type, fuel_capacity):
        
#         self.vehicle_no = vehicle_no
#         self.type = type
#         self.fuel_capacity = fuel_capacity

#     def display(self):

#         print("Vehicle No: ", self.vehicle_no)
#         print("Type: ", self.type)
#         print("Fuel Capacity: ", self.fuel_capacity)

#     def calc_fuel(self, distance):

#         milage = 20

#         fuel = distance / milage

#         print("Fuel Required:", fuel)


# # Object creation 
# v1 = Vehicle("BRAO61414", "Bike", 14)

# v1.display()

# v1.calc_fuel(200)

# products = {"Rice": 50, "Wheat": 40, "Suger": 60}

# for item in products:

#     if products[item] < 50:
#         products[item] = products[item] * 1.10


# print(products)

# class Product:
#     def __init__(self, name, price, quantity):

#         self.name = name
#         self.price = price
#         self.quantity = quantity

#     def total_cost(self):

#         return self.price * self.quantity
    
#     def update_quantity(self, q):

#         self.quantity = q

#     def display_product(self):

#         print("Product: ", self.name)
#         print("Price: ", self.price)
#         print("Quantity: ", self.quantity)

# # Crate object
# p1 = Product("Laptop", 50000, 2)

# p1.display_product()

# p1.update_quantity(3)

# print("Updated Quantity: ", p1.quantity)

# File Handling 
# r = Read
# w = write
# a = append
# x = create new File
# rb = rerad binary
# wb = write binary

# file = open("demo.txt", "w")
# file.write("Hello Python")
# file.close()

# print("Data writeen successfully")


# with open("demo.txt", "r") as f:

#     data = f.read()

#     print(data)


# with open("demo.txt", "a") as f:

#     f.write("\n Welcome to File handling")


# with open("newFile.csv", "x") as f:

#     f.write("New File created")

# with open("demo.txt", "r") as f:

#     for line in f:
#         print(line)

    
# count words in file

# with open("demo.txt", "r") as f:

#     data = f.read()

#     words = data.split()

#     print("Total Words: ", len(words))


## count vowels in file

# with open("demo.txt", "r") as f:

#     data = f.read().lower()

#     count = 0

#     for ch in data:
#         if ch in "aeiou":
#             count += 1

# print("vowels: ", count)


# import csv
# with open("attedance.csv", "w", newline="") as f:

#     writer = csv.writer(f)

#     writer.writerow(["ID", "Name", "marks"])

#     writer.writerow([1, "Abhinash", 90])
#     writer.writerow([2, "Varsha", 85])


# import csv # Comma seperated value

# with open("attedance.csv", "r") as f:

#     reader = csv.reader(f)

#     for row in reader:
#         print(row)


# import csv

# with open("attedance.csv", "a", newline="") as f:

#     writter = csv.writer(f)

#     writter.writerow([3, "Ritik", 96])


#### CSV using pandas

# import pandas as pd

# df = pd.read_csv("attedance.csv")

# print(df)

### JSON => Javascript Object Notation
# used for fata exchanging between applications

# import json

# data = {
#     "name": "Abhinash", 
#     "age": 19,
#     "city": "Banglore"
# }

# with open("data.json", "w") as f:
#     json.dump(data, f)

# import json

# with open("data.json", "r") as f:
#     data = json.load(f)

#     print(data)


# import json
# data = {"name": "Varsha", "age": 19}

# json_data = json.dumps(data)

# print(json_data)

import os

# print(os.getcwd())
# print(os.listdir())
# os.mkdir("pythonFolder")
# os.rename("demo.txt", "newdemo.txt")
# os.remove("newdemo.txt")


# Used for system-specific operations.
import sys

# print(sys.argv)
# print(sys.version)

# print("Program Started")

# # sys.exit()

# print("This will not execute")

# Handle divison by zero

# try:
#     a = 10
#     b = 0

#     print(a / b)

# except ZeroDivisionError:
#     print("cannot divide by zero")

# Handle multiple exceptions

# try:
#     num = int(input("Enter number: "))
#     result = 10 / num

#     print(result)

# except ValueError:
#     print("Invalid input")

# except ZeroDivisionError:
#     print("Division by zero not allowed")


# try:
#     print(10/2)

# except:
#     print("Error")

# finally:
#     print("program Ended")

######### Constructor Example

class Student:

    def __init__(self, name, marks):

        self.name = name
        self.marks = marks

    def display(self):

        print(self.name, self.marks)

# s1 = Student("Rahul", 90)


# s1.display()

# Inheritance

# class Parent:

#     def show(self):

#         print("Parent Class")

# class Child(Parent):

#     def display(self):
#         print("Child Class")

# obj = Child()

# obj.show()
# obj.display()

# import numpy as np

# a = np.array([1, 2, 3, 4, 5])
# b = np.array([6, 7, 8, 9, 10])

# # print(a+b)
# # print(a*b)

# print(np.mean(a))
# print(np.max(b))
# print(np.min(a))


# import pandas as pd

# data = {
#     "Name": ["A", "B"], 
#     "Marks": [90, 80]
# }

# df = pd.DataFrame(data)

# print(df)


# import pandas as pd

# df = pd.read_csv("attedance.csv")

# print(df)

# print(df.head())


