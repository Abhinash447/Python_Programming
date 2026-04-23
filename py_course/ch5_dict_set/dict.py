# list of key value pairs 
# -------------------------------
# PROS OF DICTIONARY (dict)
# -------------------------------

# 1. Fast lookup (O(1) average time)
# d = {"a": 1, "b": 2}
# print(d["a"])   # 1

# 2. Key-value mapping (very flexible)
# student = {"name": "Abhinash", "age": 21}
# print(student["name"])  # Abhinash

# 3. Mutable (can change values)
# d["a"] = 100
# print(d)  # {'a': 100, 'b': 2}

# 4. Dynamic (can add/remove anytime)
# d["c"] = 3
# d.pop("b")
# print(d)  # {'a': 100, 'c': 3}

# 5. Unique keys (no duplicates allowed)
# d = {"x": 1, "x": 2}
# print(d)  # {'x': 2}

# -------------------------------
# CONS OF DICTIONARY (dict)
# -------------------------------

# 1. No duplicate keys (data overwrite)
# d = {"a": 1, "a": 2}
# print(d)  # {'a': 2}

# 2. Keys must be immutable
# d = {[1,2]: "value"}  # ❌ Error (list not allowed as key)

# 3. Slightly more memory usage than list
# (no direct code, conceptual point)

# 4. No indexing (cannot access by position)
# d = {"a": 1, "b": 2}
# print(d[0])  # ❌ Error

# 5. Order was not guaranteed in older Python (<3.7)
# (Now order is preserved, but still not index-based)


# =================================================
# Methods on dictonary 
# get(), keys(), values(), items()
# update(), pop(), popitem()
# clear(), copy(), setdefault()
marks = {
    "Abhinash": 99,
    "Varsha": 100,
    "Ritik": 99
}

print(type(marks))
print(marks)

# pop() → remove by key
marks.pop("Abhinash")
print(marks)

# name = input("Enter name you want to search for marks: ")

# print(f"Marks of {name}: {marks.get(name, 'Not Found')}")

# marks.update({"Abhinash": 98})
# marks.update({"Abhinash": "Varsha"})

# # print(marks["vashu"])  # Returns an error
# print(marks.get("vashu"))  # Print None