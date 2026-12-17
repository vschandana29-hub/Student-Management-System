
students = []

def add_student():
    student_id = int(input("Enter Student ID: "))
    name = input("Enter Student Name: ")
    age = int(input("Enter Student Age: "))
    course = input("Enter Course: ")

    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "course": course
    }

    students.append(student)

    print("Student added successfully!")


def view_students():
    if not students:
        print("No students found")

    else:
        for i in students:
            print("--------------------")
            print("ID:", i["id"])
            print("Name:", i["name"])
            print("Age:", i["age"])
            print("Course:", i["course"])


def search_student():
    student_id = int(input("Enter Student ID to search: "))

    for i in students:
        if i["id"] == student_id:
            print("Student Found!")
            print(i)
            return

    print("Student not found")


def update_student():
    student_id = int(input("Enter Student ID to update: "))

    for i in students:
        if i["id"] == student_id:
            i["name"] = input("Enter new name: ")
            i["age"] = int(input("Enter new age: "))
            i["course"] = input("Enter new course: ")

            print("Student updated successfully!")
            return

    print("Student not found")


def delete_student():
    student_id = int(input("Enter Student ID to delete: "))

    for i in students:
        if i["id"] == student_id:
            students.remove(i)
            print("Student deleted successfully!")
            return

    print("Student not found")


while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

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
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
