import os

FILE_NAME = "student_marks.txt"


def setup_file():
    if not os.path.exists(FILE_NAME):
        f = open(FILE_NAME, "w")
        f.write("Amit,85\n")
        f.write("Riya,92\n")
        f.write("Kabir,78\n")
        f.close()


def add_marks():
    name = input("Enter student name: ").strip()
    marks_text = input("Enter marks (0-100): ").strip()

    if name == "" or not marks_text.isdigit():
        print("Invalid input! Enter a name and a number between 0 and 100.")
        return

    marks = int(marks_text)
    if marks < 0 or marks > 100:
        print("Marks must be between 0 and 100.")
        return

    f = open(FILE_NAME, "a")
    f.write(name + "," + str(marks) + "\n")
    f.close()
    print("Record for '" + name + "' (" + str(marks) + ") stored successfully.")


def show_records():
    setup_file()

    f = open(FILE_NAME, "r")
    lines = f.readlines()
    f.close()

    print("\n==========================================")
    print("           STUDENT MARKS LEDGER           ")
    print("==========================================")
    print("No.   Student Name             Marks")
    print("------------------------------------------")

    total_marks = 0
    count = 0

    for line in lines:
        line = line.strip()
        if line == "":
            continue
        parts = line.split(",")
        if len(parts) == 2:
            student_name = parts[0].strip()
            marks_text = parts[1].strip()
            if marks_text.isdigit():
                marks = int(marks_text)
                count = count + 1
                total_marks = total_marks + marks
                print(str(count) + "     " + student_name + " " * (24 - len(student_name)) + str(marks))

    print("------------------------------------------")
    if count > 0:
        average = total_marks / count
        print("Total Students : " + str(count))
        print("Total Marks    : " + str(total_marks))
        print("Class Average  : " + format(average, ".2f"))
    else:
        print("No records found.")
    print("==========================================\n")


def main():
    setup_file()

    while True:
        print("\n1. Display Records & Class Average")
        print("2. Add & Store Student Marks")
        print("3. Exit")

        choice = input("Enter choice (1-3): ").strip()

        if choice == "1":
            show_records()
        elif choice == "2":
            add_marks()
        elif choice == "3":
            print("Thank you for using Student Marks Tool. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")
if __name__ == "__main__":
    main()