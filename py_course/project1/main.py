import random

# 1 = Snake, -1 = Water, 0 = Gun
computer = random.choice([-1, 0, 1])

you_str = input("Enter your choice (s/w/g): ")
you_dict = {"s": 1, "w": -1, "g": 0}
reverse_dict = {1: "Snake", -1: "Water", 0: "Gun"}

you = you_dict[you_str]

print(f"You chose {reverse_dict[you]}")
print(f"Computer chose {reverse_dict[computer]}")

# Logic
if computer == you:
    print("Draw")
elif (you - computer) % 3 == 1:
    print("You Win!")
else:
    print("You Lose!")