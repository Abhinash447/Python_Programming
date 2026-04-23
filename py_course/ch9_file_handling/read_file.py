'''
This program reads the content of a file named "file.txt"
and prints it on the screen.
'''

# Open the file in read mode (default mode is 'r')
f = open("file.txt", "r")

# Read the entire content of the file and store in variable 'data'
data = f.read()

# Print the file content
print(data)

# Close the file to free system resources
f.close()