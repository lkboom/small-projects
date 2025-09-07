import random

roller_count = 0

while True:
    roll = input("Roll the dice (y/n): ").lower()

    if roll == "y":
        num = int(input('How many times? '))

        if num <= 0:
            print("Invalid choice, try again.")
            continue
        else:
            for i in range(num):
                pick = random.randint(1, 6)
                print(f"{pick}")

        roller_count += num
    elif roll == "n":
        print("Thanks for playing!")
        break
    else:
        print("Invalid choice! Try again")
        
    if roller_count == 1:
        print(f"You rolled {roller_count} time.")
    else:
        print(f"You rolled {roller_count} times.")