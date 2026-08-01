students = []

def add_student():
    roll = input("Enter Roll No: ")
    name = input("Enter Name: ")
    marks = float(input("Enter Marks: "))
    students.append([roll, name, marks])

def display():
    if len(students) == 0:
        print("No Records")
    else:
        for s in students:
            print(s)

def save():
    file = open("students.txt", "w")
    for s in students:
        file.write(f"{s[0]},{s[1]},{s[2]}\n")
    file.close()

while True:
    print("\n1. Add Student")
    print("2. Display Students")
    print("3. Save to File")
    print("4. Exit")

    choice = input("Enter Choice: ")

    try:
        if choice == "1":
            add_student()

        elif choice == "2":
            display()

        elif choice == "3":
            save()
            print("Saved Successfully")

        elif choice == "4":
            break

        else:
            print("Invalid Choice")

    except Exception as e:
        print("Error:", e)