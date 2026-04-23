# Tuples in Python are immutable, so they have very few methods compared to lists. That’s the key point you should remember for exams.
# Important Points (Very Important for Exam)
# Tuples are immutable → cannot change, add, or remove elements
# Only 2 main methods:
# count()
# index()

# =================================================
# Counts how many times an element appears in the tuple.
# t = (1, 2, 3, 2, 2)
# print(t.count(4))  # 3


# =================================================
# 2. index()
# Returns the first occurrence index of the element.
# t = (10, 20, 30, 20)
# print(t.index(20)) # 1

# =================================================
t = (1, 2, 3)

# print(len(t))   # 3
# print(max(t))   # 3
# print(min(t))   # 1
# print(sum(t))   # 6

a, b, c = t
print("a : ", a)
print("b : ", b)
print("c : ", c)
