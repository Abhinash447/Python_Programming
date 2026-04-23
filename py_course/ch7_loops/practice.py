# multiplication table

# n = int(input("Enter a number: "))

# for i in range(1, 11):
#     print(f"{n} X {i} = {n}*{i}")

# =========================================
# lst = ["Abhinahs", "Ashutosh", "Varsha", "Ritik"]

# for name in lst:
#     if(name.startswith("A")):
#         print(f"Hello {name}")

# ===========================================
# Check a number is prime or not

# num = int(input("Enter a number: "))

# for i in range(2, num):
#     if (num%i) == 0:
#         print("Not a Prime number")
#         break
# else:
#     print("Prime number")


# ============================================
# Sum of n number
# i = 1
# sum = 0
# n = int(input("Enter a number: "))
# while(i < n) :
#     sum += i
#     i += 1

# print(sum)


# ============================================
# Factorial of n number
# 5! = 5 X 4 X 3 X 2 X 1

# n = int(input("Enter the numebr : "))
# product = 1

# for i in range(1, n+1):
#     product = product * i


# print(f"The factorial of {n}! is {product}")


# =================================================
# pattern printing 

# n = int(input("Enter the number : "))

# for i in range(1, n+1):
#     print(" " * (n-i), end="")
#     print("*"* (2*i-1), end="")
#     print("")


# traingle
# n = int(input("Enter the number: "))

# for i in range(1, n+1):
#     print("*"* i, end="")
#     print("")

# ractange
# n = int(input("Enter The number: "))

# for i in range(1, n+1):
#     if(i == 1 or i == n):
#         print("*"*n, end="")
#     else:
#         print("*", end="")
#         print(" "*(n-2), end="")
#         print("*", end="")
#     print("")


# print the reverse table
n = int(input("Enter the number: "))

for i in range(1, 11):
    print(f"{n} X {11 - i} = {n*(11-i)}")