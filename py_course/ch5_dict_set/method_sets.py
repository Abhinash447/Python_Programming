# Sample set
s = {1, 2, 3}

# 1. add() → add one element
s.add(4)
print(s)  # {1,2,3,4}

# 2. update() → add multiple elements
s.update([5, 6, "Abhiansh"])
print(s)  # {1,2,3,4,5,6, "Abhinash"}

# 3. remove() → remove element (error if not found)
s.remove(2)
print(s)

# 4. discard() → remove element (no error if not found)
s.discard(10)  # no error

# 5. pop() → remove random element
s.pop()
print(s)

# 6. clear() → remove all elements
s.clear()
print(s)  # set()


# 7. copy() → copy set
s1 = {1, 2}
s2 = s1.copy()
print(s2)


# 8. union() → combine sets
a = {1, 2}
b = {2, 3}
print(a.union(b))  # {1,2,3}

# 9. intersection() → common elements
print(a.intersection(b))  # {2}

# 10. difference() → elements in a not in b
print(a.difference(b))  # {1}

# 11. symmetric_difference() → uncommon elements
print(a.symmetric_difference(b))  # {1,3}


