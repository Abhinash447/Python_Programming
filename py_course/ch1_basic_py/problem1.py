# import pyttsx3
# engine = pyttsx3.init()

# engine.say("Hey let me know warsha loves Abhinash or not")
# engine.runAndWait()


# 2nd 

import os

# specify directory path (you can change this)
path = "/home/desktop"

# get list of files and directories
contents = os.listdir(path)

# print each item
for item in contents:
    print(item)

