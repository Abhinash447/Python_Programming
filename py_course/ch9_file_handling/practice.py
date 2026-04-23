# f = open("file.txt")

# data = f.read()
# print(data)

# if("Abhiansh" in data):
#     print("Abhinash is present in the data")
# else:
#     print("Abhinash is not present in the data")

# f.close()



# ==============================================
# Game

import random

def game():
    print("You are playing the game.. ")
    score = random.randint(1, 62)
    print(f"Your score: {score}")

    # Fetch the hiscore
    with open("hiscore.txt") as f:
        hiscore = f.read()
        if(hiscore != ""):
            hiscore = int(hiscore)
        else:
            hiscore = 0

    print(f"You score: {score}")

    if(score > hiscore):
        # write this hiscore to the file
        with open("hiscore.txt", "w") as f:
            f.write(str(score))

    return score

game()