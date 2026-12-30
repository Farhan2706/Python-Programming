import random

while(1):
    print("\n---Snake Water Gun Game---")
    print("1. Play")
    print("2. Exit")

    choice = int(input("Enter your Choice : "))

    if(choice == 1):

        dict = {
            1 : "Snake",
            2 : "Water",
            3 : "Gun"
        }

        print("\n---Menu---")
        print("1. Snake")
        print("2. Water")
        print("3. Gun")

        computer = random.choice([1,2,3])

        you = int(input("Enter your choice : "))
        if(you not in [1,2,3]):
            print("\nInvalid Choice\nEnter Again")
            continue

        print(f"\nYou Chose : {dict[you]}\nComputer Chose : {dict[computer]}")

        if(computer ==  you):
            print("Draw")
        else:
            if(computer == 1 and you == 2):
                print("You Lose!")
            elif(computer == 1 and you == 3):
                print("You Win!")
            elif(computer == 2 and you == 1):
                print("You Win!")
            elif(computer == 2 and you == 3):
                print("You Lose!")
            elif(computer == 3 and you == 1):
                print("You Lose!")
            elif(computer == 3 and you == 2):
                print("You Win!")
            else:
                print("\nSomething went wrong!")

    elif(choice == 2):
        print("\nThanks for Playing")
        break
    else:
        print("\nInvalid Choice!\nEnter Again")