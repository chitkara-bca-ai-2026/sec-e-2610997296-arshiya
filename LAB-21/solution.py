import os

FILE_NAME = "daily_log.txt"


def add_entry(message):
    # "a" means append: adds new text without deleting old text
    with open(FILE_NAME, "a") as f:
        f.write(message + "\n")
    print("Saved!")


def show_log():
    print("\n--- Daily Log ---")

    if not os.path.exists(FILE_NAME):
        print("No log file yet. (0 entries)")
        return

    with open(FILE_NAME, "r") as f:
        lines = f.readlines()

    if len(lines) == 0:
        print("No entries yet. (0 entries)")
        return

    number = 1
    for line in lines:
        print(str(number) + ". " + line.strip())
        number = number + 1

    print("Total entries: " + str(len(lines)))


while True:
    print("\n1. Add Entry")
    print("2. Show Log")
    print("3. Exit")
    choice = input("Enter 1, 2, or 3: ")

    if choice == "1":
        msg = input("Write your log: ")
        add_entry(msg)
    elif choice == "2":
        show_log()
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Wrong choice. Try again.")