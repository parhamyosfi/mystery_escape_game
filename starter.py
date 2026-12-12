
def show_intro():
    print("==============================")
    print("     MYSTERY ESCAPE GAME")
    print("          VERSION 1.1")
    print("==============================")
    print()
    print("You wake up in a locked room.")
    print("You need to find a way to escape.")
    print()


def play_room():
    has_key = False
    hint_level = 0
    hints_used = 0
    score = 0

    while True:
        print()
        print("What do you want to do?")
        print("1. Check the door")
        print("2. Look under the table")
        print("3. Look at the window")
        print("4. Get a hint")
        print("5. Check your score")

        choice = input("Choose 1, 2, 3, 4, or 5: ")

        if choice == "1":
            if has_key:
                print()
                print("You use the key.")
                print("The door opens!")
                print("You escaped the room!")

                score += 100

                print()
                print("==============================")
                print("       GAME COMPLETED")
                print("==============================")
                print(f"Keys found: 1")
                print(f"Hints used: {hints_used}")
                print(f"Final score: {score}")
                print("==============================")
                return

            else:
                print()
                print("The door is locked.")

        elif choice == "2":
            if has_key:
                print()
                print("There is nothing else under the table.")

            else:
                print()
                print("You found a small key!")
                print("+50 points!")
                has_key = True
                score += 50

        elif choice == "3":
            print()
            print("The window is too high to reach.")

        elif choice == "4":
            print()

            if not has_key:
                if hint_level < 1:
                    print("HINT: There might be something useful under the table.")
                    hint_level = 1
                    hints_used += 1
                    score -= 10
                    print("-10 points!")

                else:
                    print("You have already received this hint.")

            else:
                if hint_level < 2:
                    print("HINT: You have the key! Try checking the door.")
                    hint_level = 2
                    hints_used += 1
                    score -= 10
                    print("-10 points!")

                else:
                    print("You have already received this hint.")

        elif choice == "5":
            print()
            print(f"Current score: {score}")
            print(f"Hints used: {hints_used}")

        else:
            print()
            print("Invalid choice! Please choose between 1 and 5.")


def main():
    show_intro()
    play_room()


main()
