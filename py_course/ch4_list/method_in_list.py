# Create a list with different types of elements (string, boolean, int, float)
# friends = ["Abhinash", False, 12315, "Varsha", "Ashutosh", 0.235]
# print(friends)

# friends.append("Bittu")

# print(friends)

# friends.sort()
# print(friends)


# =====================================
# 1. Adding Elements  => list.append("what")

# lst = [1,2, 3]

# lst.append(4)   # adds single element → [1,2,3,4]
# print(lst)

# lst.extend([5, 6])  # adds multiple elements → [1,2,3,4,5,6]
# print(lst)

# lst.insert(1, 10)  # insert at index → [1,10,2,3,4,5,6]

# print(lst)


# =================================================
# 2. Removing Elements

# lst = [1, 2, 3, 2]
# lst.sort()
# print(lst)

# lst.insert(3, 0)
# print(lst)

# lst.remove(2)
# print(lst)


# lst.remove(2) # removes first occurrence → [1,3,2]
# print(lst)

# lst.pop() # removes last element → [1,3]
# print(lst)  

# lst.pop(0)  # removes element at index → [3]
# print(lst)

# lst.clear()     # removes all → []
# print(lst)

# ==============================================
# 3. Modifying & Ordering
lst = [3, 1, 4, 2]
lst.sort()  # ascending → [1,2,3,4]
lst.sort(reverse=True)  # descending → [4,3,2,1]
lst.reverse()  # reverse list

# ==============================================
# 4. Searching & Counting
# lst = [1, 2, 3, 2]
# print(lst.index(2))  # index of first occurrence → 1
# print(lst.count(2))  # count of numebr 2 

# ===============================================
# 5. Copying Lists

# lst = [1, 2, 3, 2]

# print(max(lst))
# print(sum(lst))
# print(min(lst))
