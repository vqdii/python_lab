class Person:
    def __init__(self, name):
        self.name = name

    def info(self):
        return f"Ім'я: {self.name}"


class Student(Person):
    def __init__(self, name, group):
        super().__init__(name)
        self.group = group

    def info(self):
        return f"Учень: {self.name}, група: {self.group}"


class Teacher(Person):
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject

    def info(self):
        return f"Викладач: {self.name}, предмет: {self.subject}"


class Course:
    def __init__(self, title, teacher):
        self.title = title
        self.teacher = teacher
        self.students = []

    def add_student(self, student):
        for existing in self.students:
            if existing.name.lower() == student.name.lower():
                return False
        self.students.append(student)
        return True

    def remove_student(self, name):
        for student in self.students:
            if student.name.lower() == name.lower():
                self.students.remove(student)
                return True
        return False

    def show_students(self):
        print(f"Курс: {self.title}")
        print(f"Викладач: {self.teacher.name}")
        print("Студенти:")
        for number, student in enumerate(self.students, start=1):
            print(f"{number}. {student.name} ({student.group})")


print("Завдання 1")
student1 = Student("Anna Ivanenko", "IT-10")
student2 = Student("Petro Shevchenko", "IT-11")
print(student1.info())
print(student2.info())

print("\nЗавдання 2")
people = [
    Person("Ivan Komarov"),
    Student("Anna Ivanenko", "IT-10"),
    Student("Petro Shevchenko", "IT-11"),
    Teacher("Olena Kovalenko", "Python"),
]
for person in people:
    print(person.info())

print("\nЗавдання 3")
teacher = Teacher("Olena Kovalenko", "Python")
course = Course("Python", teacher)
course.add_student(Student("Anna Ivanenko", "IT-10"))
course.add_student(Student("Ivan Petrenko", "IT-10"))
course.add_student(Student("Olha Melnyk", "IT-11"))
course.add_student(Student("Maksym Bondar", "IT-11"))

if not course.add_student(Student("anna ivanenko", "IT-10")):
    print("Студент із таким ПІБ уже є в курсі.")

course.remove_student("Ivan Petrenko")
course.show_students()
