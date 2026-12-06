# Name: Maribel Frianeza
# Section: IV-BSIT B
# Activity: P7 - Student Management System with Classes
# Date: December 6, 2026


# The Class 1: Teacher
class Teacher:
    def __init__(self, name, subject):
        self.name = name
        self.subject = subject

    def display(self):
        print("Teacher:", self.name, "| Subject:", self.subject)


# The Class 2: Student
class Student:
    def __init__(self, student_id, name, grade): 
        self.student_id = student_id
        self.name = name
        self.__grade = grade      # this is the private attribute

    # This reads the private grade
    def get_grade(self):
        return self.__grade

    # This changes the private grade (reject values outside 0 to 100)
    def set_grade(self, new_grade):
        if new_grade >= 0 and new_grade <= 100:
            self.__grade = new_grade
            print("Grade of", self.name, "changed to", new_grade)
        else:
            print("Invalid grade", new_grade, "- must be from 0 to 100")

    #This is to update the student's name and grade
    def update_info(self, new_name, new_grade):
        self.name = new_name
        self.set_grade(new_grade)

    # This is to display the student's information
    def display_info(self):
        print("ID:", self.student_id, "| Name:", self.name, "| Grade:", self.__grade)


# The Class 3: Classroom (has one Teacher and many Students)
class Classroom:
    def __init__(self, room_name, teacher):
        self.room_name = room_name
        self.teacher = teacher
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    # This is to list the teacher and all students in the classroom
    def list_students(self):
        print("\nClassroom:", self.room_name)
        self.teacher.display()
        for student in self.students:
            student.display_info()


# The main program
teacher = Teacher("Mr. Fernandez", "Programming")
room = Classroom("Room 101", teacher)

# To create 3 students and add them to the classroom
room.add_student(Student("S-001", "Maribel Frianeza", 87))
room.add_student(Student("S-002", "Jasmine L. Santos", 93))
room.add_student(Student("S-003", "Ericka Joy Palma", 79))

print("--- Before update ---")
room.list_students()

# To update one student (Bea Lopez)
print("\n--- Update Jasmine L. Santos ---")
room.students[1].update_info("Jasmine L. Santos", 96)

# To try an invalid grade
print("\n--- Invalid grade ---")
room.students[2].set_grade(150)
print("Ericka Joy Palma's grade is still:", room.students[2].get_grade())

print("\n--- After update ---")
room.list_students()
