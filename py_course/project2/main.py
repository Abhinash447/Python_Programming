import random
n = random.randint(1, 100)
print(n)
a = -1
guess = 0
while(a != n):
    a = int(input("Guess the number: "))

    if(a > n):
        print("Lower number please")
        guess += 1
    elif(a < n):
        print("Higher number please")
        guess += 1

print(f"You have guessesd the number {n} correctly in {guess} attempts")
# print(guess)
