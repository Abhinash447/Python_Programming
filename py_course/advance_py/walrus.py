# # Using walrus operator
# if (n := len([1, 2, 3, 4, 5])) > 3:
#     print(f"List is too long ({n} element, exprected <= 3)") # Output: List is too long (5 elements, expected <= 3)


# ========================= Types ==================
# n : int = 5

# name: str = "Abhinash"

# def sum(a: int, b: int) -> int:
#     return a+b

# print(sum(2, 3))



# ======================= Typing Modules ============
# from typing import List, Tuple, Dict, Union

# # List of intergers
# number: List[int] = [1, 2, 3, 4, 5]

# # Tuple of a string and an integer
# person: Tuple[str, int] = {"Ali"}


# Exception handling 
try:
    a = int(input("Enter a number : "))
    print(a)
except:
    print("Please enter a valid integer")


print("Abhinash")



