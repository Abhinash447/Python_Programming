# =================== String =================
# Properties of Strings:

# Immutable (cannot be changed)
# Ordered (indexing starts from 0)
# Supports slicing and iteration
# Can be concatenated and repeated (+, *)
# Has many built-in methods
# Supports Unicode characters

# Cons of Strings:

# Cannot modify directly
# Uses more memory (new object created on change)
# Slow for repeated concatenation in loops
# Sensitive to extra spaces and formatting

# Take a input name from user and print them using f-string 

# name = input("Enter your name : ")
# print(f"Your name is {name}")  # f-sting 

# Create a template letter with placeholders for Name and Date
# letter = ''' Dear <|Name|>, 
#             You are selected!
#             <|Date|> '''

# Replace the placeholder <|Name|> with "Abhinash"
# Then replace the placeholder <|Date|> with "05 May 2006"
# The replace() method returns a new string each time, so we chain them
# print(letter.replace("<|Name|>", "Abhinash").replace("<|Date|>", "05 May 2006"))


# =================================================
# name = " Hii varsha    i think you are   good so what are    you doing ?   "

# # Split the string into words (removes all extra spaces)
# # Then join them back with a single space
# cleaned = " ".join(name.split())
# print(cleaned)

letter  = "Dear Abhinash, \n\t This python course is nice.\nThanks!"
print(letter)