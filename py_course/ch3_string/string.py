# name = "Abhiansh"
# nameshort = name[0:3]  # start from index 0 all the way till 3 (excluding 3)
# print(name)
# print(nameshort)

# print(len(name))


# ===========================================
# Negative indexing 
# name2 = "Varsha" 
# # indexes -6,-5,-4,-3,-2,-1

# print(name2[-4 : -1])  # count from last by oth idexing 
# print(name2[1 : 4]) # 1st idx to 4-1
# print(name2[0:])  # 0th idx to len(name2)
# print(name2[:4])  # 0th idx to len-1


# =============================================
# str = "123456789"
# print(len(str)) # give length of str
# print("skip the chars: ", str[0:9:2]) # 0th idx to lest idx with skipping 2 (how much char you want to skip) chars
# print(capatilize())

# ====================================
# Important function in stirng 
# upper(), lower(), capitalize(), title()
# find(), count(), startswith(), endswith()
# strip(), replace(), split(), join()
# isalnum(), isalpha(), isdigit()
# format(), f-string

#===============================================

# ================================================
# 1. Case Conversion Functions
# s = "hello world"
# print(s.upper())  # HELLO WORLD
# print(s.lower())  # hello world
# print(s.capitalize()) # Hello World
# print(s.swapcase()) # HELLO WORLD -> hello world (reverse case)




# ===============================================
# 2. Searching Functions
# s = "python programming"
# print(s.find("pro")) # index of substring
# print(s.count("m")) # count occurrence
# print(s.startswith("py")) # True
# print(s.endswith("ing"))  #True
# print("thon" in s) # True


# =============================================
# 3. Modification Functions
# s = "   hello python  "
# print(s.strip()) # remove spaces
# print(s.lstrip()) # left trim
# print(s.rstrip()) # right trim


# print(s.replace("python", "world"))

# words = "a, b, c"
# print(words.split(","))  # ['a','b','c']
# print("-".join(["a", "b", "c"]))  # a-b-c


# ===================================================
# 4. Checking Functions
# s = "123abc"
# print(s.isalnum())  # True alpha(alphabet) numberic (letter + number) 
# print(s.isalpha())  # False 
# print(s.isdigit()) # False
# print("123".isdigit()) # True
# print("  ".isspace()) # True



# ============================================
# 5. Formatting Functions
# name = "Abhinash"
# age = 19
# print(f"My age is {name} and age is {age}")  # f-string
# print("My name is {} and age is {}".format(name, age))





