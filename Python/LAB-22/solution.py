import os

if not os.path.exists("report.txt"):
    f = open("report.txt", "w")
    f.write("Annual Technology and AI Progress Report.\n")
    f.write("The adoption of artificial intelligence has accelerated enterprise business value.\n")
    f.write("AI algorithms improved diagnostic accuracy in healthcare operations.\n")
    f.write("Data engineering pipelines were upgraded to support real-time data streaming.\n")
    f.write("The company plans further investments in AI research and machine learning.\n")
    f.close()

while True:
    print("\n1. Search Keyword")
    print("2. View Document")
    print("3. Exit")
    choice = input("Enter choice (1-3): ")

    f = open("report.txt", "r")
    lines = f.readlines()
    f.close()

    if choice == "1":
        word = input("Enter keyword: ").lower()
        total = 0
        for i in range(len(lines)):
            line = lines[i].strip()
            count = line.lower().count(word)
            if count > 0:
                total += count
                print("Line", i + 1, "[" + str(count) + "]:", line)
        print("Total occurrences:", total)

    elif choice == "2":
        for i in range(len(lines)):
            print(str(i + 1) + ":", lines[i].strip())

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")