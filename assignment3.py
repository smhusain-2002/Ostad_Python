class Student:
    # Acts as both the default and the parameterized constructor
    def __init__(self, name="Unknown", student_id=0):
        self.name = name
        self.student_id = student_id

    def display_details(self):
        print(f"Student Name: {self.name}")
        print(f"Student ID  : {self.student_id}")

    def calculate_grade(self):
        # Empty placeholder method, to be implemented later
        pass


# --- Testing the constructors ---

# 1. Default constructor (no arguments)
student1 = Student()
print("Student 1:")
student1.display_details()

print()

# 2. Parameterized constructor (both arguments)
student2 = Student("Ayesha Rahman", 1021)
print("Student 2 (parameterized constructor):")
student2.display_details()

print()

# 3. Parameterized constructor using keyword arguments
student3 = Student(name="Tanvir Hasan", student_id=1022)
print("Student 3 (keyword arguments):")
student3.display_details()

print()

# 4. Partially parameterized (only name given, ID falls back to default)
student4 = Student("Nusrat Jahan")
print("Student 4 (partial arguments):")
student4.display_details()

print()

# 5. Calling the placeholder method (runs without error, does nothing)
print("Calling placeholder method on student2:")
result = student2.calculate_grade()
print("Returned:", result)



# ---------- Base class ----------
class Person:
    def __init__(self, name="Unknown", age=0):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hi, I'm {self.name}, {self.age} years old.")

    def role(self):
        print("Role: Person")


# ---------- SINGLE inheritance ----------
# Student inherits from Person (one parent, one child)
class Student(Person):
    def __init__(self, name="Unknown", age=0, student_id=0):
        super().__init__(name, age)
        self.student_id = student_id

    # Overrides Person.introduce()
    def introduce(self):
        super().introduce()
        print(f"I'm a student with ID {self.student_id}.")

    # Overrides Person.role()
    def role(self):
        print("Role: Student")


# ---------- HIERARCHICAL inheritance ----------
# Teacher also inherits from Person, so Person now has multiple children
class Teacher(Person):
    def __init__(self, name="Unknown", age=0, subject="General"):
        super().__init__(name, age)
        self.subject = subject

    # Overrides Person.introduce()
    def introduce(self):
        print(f"Hello, I'm {self.name}. I teach {self.subject}.")

    # Overrides Person.role()
    def role(self):
        print("Role: Teacher")


# ---------- MULTILEVEL inheritance ----------
# Person -> Student -> GraduateStudent (a chain of three levels)
class GraduateStudent(Student):
    def __init__(self, name="Unknown", age=0, student_id=0, thesis="None"):
        super().__init__(name, age, student_id)
        self.thesis = thesis

    # Overrides Student.introduce()
    def introduce(self):
        super().introduce()
        print(f"I'm researching: {self.thesis}.")

    # Overrides Student.role()
    def role(self):
        print("Role: Graduate Student")


# ---------- Testing ----------
print("=== Base class: Person ===")
p = Person("Rahim", 40)
p.introduce()
p.role()

print("\n=== Single inheritance: Person -> Student ===")
s = Student("Ayesha", 20, 1021)
s.introduce()
s.role()

print("\n=== Hierarchical inheritance: Person -> Student, Teacher ===")
t = Teacher("Mr. Karim", 45, "Mathematics")
t.introduce()
t.role()

print("\n=== Multilevel inheritance: Person -> Student -> GraduateStudent ===")
g = GraduateStudent("Tanvir", 24, 2045, "Network Optimization")
g.introduce()
g.role()

print("\n=== Polymorphism: same call, different behavior ===")
for person in [p, s, t, g]:
    person.role()

print("\n=== Checking inheritance relationships ===")
print("Student is a Person?        ", issubclass(Student, Person))
print("Teacher is a Person?        ", issubclass(Teacher, Person))
print("GraduateStudent is a Student?", issubclass(GraduateStudent, Student))
print("GraduateStudent is a Person? ", issubclass(GraduateStudent, Person))
print("Teacher is a Student?        ", issubclass(Teacher, Student))