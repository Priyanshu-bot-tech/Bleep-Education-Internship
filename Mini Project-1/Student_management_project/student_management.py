class Person:

    def __init__(self, student_id, name):
        self._student_id = student_id
        self._name = name


class Student(Person):

    def __init__(self, student_id, name, marks):
        super().__init__(student_id, name)
        self.__marks = marks

    def get_id(self):
        return self._student_id

    def get_name(self):
        return self._name

    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):
        self.__marks = marks

    def average(self):
        total = 0
        for mark in self.__marks:
            total += mark
        return total / len(self.__marks)

    def display(self):
        print("\n--------------------------")
        print("Student ID :", self._student_id)
        print("Name       :", self._name)
        print("Marks      :", self.__marks)
        print("Average    :", self.average())
        print("--------------------------")


class StudentManager:

    def __init__(self):
        self.students = []
        self.load_data()

    def add_student(self):
        try:
            sid = input("Enter Student ID: ")
            name = input("Enter Name: ")

            m1 = int(input("Enter Mark 1: "))
            m2 = int(input("Enter Mark 2: "))
            m3 = int(input("Enter Mark 3: "))

            marks = [m1, m2, m3]

            student = Student(sid, name, marks)
            self.students.append(student)

            print("Student Added Successfully.")

        except ValueError:
            print("Invalid Input!")

    def display_students(self):
        if len(self.students) == 0:
            print("No Records Found.")
            return

        for student in self.students:
            student.display()

    def search_student(self):
        sid = input("Enter Student ID: ")

        for student in self.students:
            if student.get_id() == sid:
                student.display()
                return

        print("Student Not Found.")

    def update_student(self):
        sid = input("Enter Student ID: ")

        for student in self.students:

            if student.get_id() == sid:

                try:
                    m1 = int(input("Enter New Mark 1: "))
                    m2 = int(input("Enter New Mark 2: "))
                    m3 = int(input("Enter New Mark 3: "))

                    student.set_marks([m1, m2, m3])

                    print("Student Updated Successfully.")

                except ValueError:
                    print("Invalid Input!")

                return

        print("Student Not Found.")

    def delete_student(self):
        sid = input("Enter Student ID: ")

        for student in self.students:
            if student.get_id() == sid:
                self.students.remove(student)
                print("Student Deleted Successfully.")
                return

        print("Student Not Found.")

    def calculate_average(self):
        sid = input("Enter Student ID: ")

        for student in self.students:
            if student.get_id() == sid:
                print("Average Marks:", student.average())
                return

        print("Student Not Found.")

    def save_data(self):
        try:
            file = open("students.txt", "w")

            for student in self.students:

                marks = student.get_marks()

                file.write(student.get_id() + "," + student.get_name() + "," + str(marks[0]) + "," +str(marks[1]) + "," +str(marks[2]) + "\n"
                )

            file.close()
            print("Data Saved Successfully.")

        except Exception:
            print("Error Saving File.")

    def load_data(self):
        try:
            file = open("students.txt", "r")

            for line in file:

                data = line.strip().split(",")

                sid = data[0]
                name = data[1]

                marks = [
                    int(data[2]),
                    int(data[3]),
                    int(data[4])
                ]

                student = Student(sid, name, marks)
                self.students.append(student)

            file.close()

        except FileNotFoundError:
            pass


manager = StudentManager()

while True:

    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Calculate Average")
    print("7. Save Records")
    print("8. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        manager.add_student()

    elif choice == "2":
        manager.display_students()

    elif choice == "3":
        manager.search_student()

    elif choice == "4":
        manager.update_student()

    elif choice == "5":
        manager.delete_student()

    elif choice == "6":
        manager.calculate_average()

    elif choice == "7":
        manager.save_data()

    elif choice == "8":
        manager.save_data()
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")