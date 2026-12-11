import csv

while True:
    print("\n1. All Students")
    print("2. Marks > 50")
    print("3. Exit")
    ch = input("Choice: ")

    if ch == "1":
        with open("students_data.csv") as f:
            rows = list(csv.DictReader(f))
        for student in rows:
            print(
                student["Roll No"],
                student["Name"],
                student["Subject"],
                student["Marks"],
            )
        print("Total:", len(rows))

    elif ch == "2":
        with open("students_data.csv") as f:
            rows = list(csv.DictReader(f))
        count = 0
        for student in rows:
            marks = int(student["Marks"])
            if marks > 50:
                print(
                    student["Roll No"],
                    student["Name"],
                    student["Subject"],
                    marks,
                )
                count += 1
        print("Passed:", count)

    elif ch == "3":
        break