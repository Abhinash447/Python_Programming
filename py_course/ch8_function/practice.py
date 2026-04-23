# a = 1
# b = 2
# c = 3

# def greatest(a, b, c) :
#     if(a > b and a > c):
#         print(f"{a} is the greatest number")
#     elif(b > a and b > c):
#         print(f"{b} is the greatest number")
#     else:
#         print(f"{c} is the greatest number")

# greatest(a, b, c)


# =================================================
# Convert farenhieght to celcious

# def f_to_c():
#     f = int(input("Enter value in feranheight : "))

#     c = 5 * (f-32)/9
#     print(f"ferenheight {f} to celcious : {round(c, 2)}")

# f_to_c();

# def sum(n):
#     if(n == 1):
#         return 1
#     return n + sum(n-1)

# print(sum(5))


# ==========================================
# Pattern printing

# def pattern(n):
#     if(n == 0):
#         return
    
#     print("*" * n)
#     pattern(n-1)

# pattern(5)

# =================================================
# Conversion of inch_ to_centimeter

# def inch_to_cms(inch):
#     return inch * 2.54

# print(inch_to_cms(5))


# ===============================================
# ============================================

# lst = ["AbhinRaj", "Varsha", "Jais", "Raj"]

# def rem(lst, word):
#     new_lst = []

#     for item in lst:
#         if not(item == word):
#             new_lst.append(item.strip(word))
        
#     return new_lst

# print(rem(lst, "Raj"))


# ==============================================
# function of a multiplication table

def mul_table(n):
    for i in range(1, 11):
        print(f"{i} X {n} = {i*n}")

mul_table(5)