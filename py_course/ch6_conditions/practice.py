# a = int(input("enter number a : "))
# b = int(input("enter number b : "))
# c = int(input("enter number c : "))
# d = int(input("enter number d : "))

# if(a > b and a > c and a > d):
#     print("a is the gratest number: ", a)
# elif(b > c and b > a and b > d):
#     print("b is the gratest number: ", b)
# elif(c > a and c > b and c > d):
#     print("C is the gratest number: ", c)
# else:
#     print("D is the greatest number: ", d)


# print("Greatest number: ", max(a, b, c, d))

# ==================================================
# marks based problem 
marks1 = int(input("ENter Marks 1: "))
marks2 = int(input("ENter Marks 2: "))
marks3 = int(input("ENter Marks 3: "))

total_marks = marks1 + marks2 + marks3
total_percentage = (total_marks)/3

if(total_percentage >= 40 and marks1 >= 33 and marks2 >= 33 and marks3 >= 33):
    print("You are pass")
else:
    print("You faild, try again next year")


