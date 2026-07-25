# Student Information Management System

students = []


def show_menu():
    print("\n" + "=" * 50)
    print("    STUDENT INFORMATION MANAGEMENT SYSTEM")
    print("=" * 50)
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")
    print("=" * 50)


def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "Fail"


def add_student():
    print("\n----- Add Student -----")

    name = input("Enter Student Name: ")
    reg_no = input("Enter Register Number: ")
    department = input("Enter Department: ")

    python_marks = float(input("Enter Python Marks: "))
    c_marks = float(input("Enter C Programming Marks: "))
    english_marks = float(input("Enter English Marks: "))

    student = {
        "Name": name,
        "Register Number": reg_no,
        "Department": department,
        "Python": python_marks,
        "C Programming": c_marks,
        "English": english_marks
    }

    students.append(student)
    print("\n✅ Student added successfully!")


def view_students():

    if len(students) == 0:
        print("\nNo student records found.")
        return

    print("\n========== STUDENT RECORDS ==========")

    for student in students:

        total = student["Python"] + student["C Programming"] + student["English"]
        average = total / 3
        percentage = average
        grade = calculate_grade(average)

        print("\n-----------------------------------")
        print("Name             :", student["Name"])
        print("Register Number  :", student["Register Number"])
        print("Department       :", student["Department"])
        print("Python Marks     :", student["Python"])
        print("C Programming    :", student["C Programming"])
        print("English Marks    :", student["English"])
        print("Total            :", total)
        print("Average          :", round(average, 2))
        print("Percentage       :", round(percentage, 2), "%")
        print("Grade            :", grade)
        print("-----------------------------------")


def search_student():

    reg_no = input("\nEnter Register Number to Search: ")

    for student in students:

        if student["Register Number"] == reg_no:

            total = student["Python"] + student["C Programming"] + student["English"]
            average = total / 3
            percentage = average
            grade = calculate_grade(average)

            print("\n========== STUDENT FOUND ==========")
            print("Name             :", student["Name"])
            print("Register Number  :", student["Register Number"])
            print("Department       :", student["Department"])
            print("Python Marks     :", student["Python"])
            print("C Programming    :", student["C Programming"])
            print("English Marks    :", student["English"])
            print("Total            :", total)
            print("Average          :", round(average, 2))
            print("Percentage       :", round(percentage, 2), "%")
            print("Grade            :", grade)
            return

    print("\nStudent not found.")


def update_student():

    reg_no = input("\nEnter Register Number to Update: ")

    for student in students:

        if student["Register Number"] == reg_no:

            print("\nStudent Found")

            student["Name"] = input("Enter New Name: ")
            student["Department"] = input("Enter New Department: ")
            student["Python"] = float(input("Enter New Python Marks: "))
            student["C Programming"] = float(input("Enter New C Programming Marks: "))
            student["English"] = float(input("Enter New English Marks: "))

            print("\n✅ Student updated successfully!")
            return

    print("\nStudent not found.")


def delete_student():

    reg_no = input("\nEnter Register Number to Delete: ")

    for student in students:

        if student["Register Number"] == reg_no:
            students.remove(student)
            print("\n✅ Student deleted successfully!")
            return

    print("\nStudent not found.")


# Main Program

while True:

    show_menu()

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("\nThank you for using Student Information Management System.")
        break

    else:
        print("\nInvalid choice! Please enter a number between 1 and 6.")