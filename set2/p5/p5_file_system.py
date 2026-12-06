# Name: Maribel frianeza
# Section: IV-BSIT B
# Activity: P5 - Student Information File System
# Date: December 6, 2026


FILENAME = "students.txt"


# This will load the records into the application on program start
def load_students():
    students = []
    try:
        with open(FILENAME, "r") as file:
            for line in file:
                line = line.strip()
                if line != "":
                    # split the line into [id, name, course, average]
                    students.append(line.split("|"))
        print("Loaded", len(students), "record(s).")
    except FileNotFoundError:
        # no file yet, so start with an empty list
        print("students.txt not found. Starting with an empty list.")
    return students


# It writes all the entries into the file (overwriting any old data)
def save_students(students):
    with open(FILENAME, "w") as file:
        for s in students:
            file.write(s[0] + "|" + s[1] + "|" + s[2] + "|" + s[3] + "\n")
    print("Saved to file.")


# It will keep on requesting the average until the user inputs a correct value
def ask_average(message):
    while True:
        try:
            average = float(input(message))
            if average < 0 or average > 100:
                print("Average must be from 0 to 100.")
            else:
                return str(average)
        except ValueError:
            # letters were typed instead of a number
            print("Invalid input. Please type a number (example: 89.5).")


# This is use to find student by id; returns None if not found
def find_student(students, student_id):
    for s in students:
        if s[0] == student_id:
            return s
    return None


# This will show only one student
def show_student(s):
    print("ID:", s[0], "| Name:", s[1], "| Course/Section:", s[2], "| Average:", s[3])


# 1. This will add a student
def add_student(students):
    student_id = input("Student ID: ").strip()
    if find_student(students, student_id) is not None:
        print("That ID already exists.")
        return
    name = input("Full name: ").strip()
    course = input("Course/Section: ").strip()
    average = ask_average("General average: ")

    student = [student_id, name, course, average]
    students.append(student)

    # The "a" will adds the new line at the end of the file
    with open(FILENAME, "a") as file:
        file.write("|".join(student) + "\n")
    print("Student added and saved.")


# 2. This will display all students
def display_all(students):
    if len(students) == 0:
        print("No records yet.")
    for s in students:
        show_student(s)


# 3. This will search by ID
def search_student(students):
    student_id = input("Enter student ID to search: ").strip()
    s = find_student(students, student_id)
    if s is None:
        print("Student not found.")
    else:
        show_student(s)


# 4. This will update a student
def update_student(students):
    student_id = input("Enter student ID to update: ").strip()
    s = find_student(students, student_id)
    if s is None:
        print("Student not found.")
        return

    print("Current record:")
    show_student(s)
    print("Press Enter to keep the old value.")

    name = input("New full name: ").strip()
    if name != "":
        s[1] = name

    course = input("New course/section: ").strip()
    if course != "":
        s[2] = course

    average = input("New general average: ").strip()
    if average != "":
        try:
            number = float(average)
            s[3] = str(number)
        except ValueError:
            print("Invalid average. Old average kept.")

    save_students(students)


# This is the main program for the student information file system.
# It will keep on looping until the user chooses to exit.
students = load_students()

while True:
    print("\n===== STUDENT INFORMATION FILE SYSTEM =====")
    print("1. Add student")
    print("2. Display all students")
    print("3. Search by ID")
    print("4. Update student")
    print("5. Exit")
    choice = input("Choose (1-5): ").strip()

    if choice == "1":
        add_student(students)
    elif choice == "2":
        display_all(students)
    elif choice == "3":
        search_student(students)
    elif choice == "4":
        update_student(students)
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please type 1 to 5.")

