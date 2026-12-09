# завдання 1
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def info(self):
        print(f"{self.width} × {self.height}: площа = {self.area()}, периметр = {self.perimeter()}")


rect1 = Rectangle(5, 3)
rect2 = Rectangle(10, 4)
rect1.info()
rect2.info()
print(rect1.area(), rect1.perimeter())
print(rect2.area(), rect2.perimeter())


# завдання 2
class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        if 1 <= grade <= 12:
            self.grades.append(grade)
        else:
            print(f"Некоректна оцінка: {grade}")

    def average(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)

    def __str__(self):
        return f"{self.name}: {self.grades}, середній = {self.average():.2f}"


student = Student("Ivan Petrenko")
student.add_grade(10)
student.add_grade(12)
student.add_grade(15)
student.add_grade(9)
print(student)


# завдання 3
students = [
    Student("Anna"),
    Student("Ivan"),
    Student("Olha"),
    Student("Petro"),
    Student("Maria"),
]

grades_data = [
    [10, 11, 11],
    [9, 10, 9, 10],
    [12, 11, 11],
    [8, 9, 10],
    [12, 11, 11],
]

for s, grades in zip(students, grades_data):
    for g in grades:
        s.add_grade(g)

for s in students:
    print(f"{s.name} — {s.average():.2f}")

best_average = students[0].average()
for s in students:
    if s.average() > best_average:
        best_average = s.average()

best_students = []
for s in students:
    if s.average() == best_average:
        best_students.append(s)

if len(best_students) == 1:
    print(f"Найкращий результат: {best_students[0].name} — {best_average:.2f}")
else:
    print(f"Найкращий результат ({best_average:.2f}) у учнів:")
    for s in best_students:
        print(f"{s.name} — {s.average():.2f}")


# завдання 4
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print(f"Помилка: некоректна сума поповнення {amount}")
            return
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            print(f"Помилка: некоректна сума списання {amount}")
            return
        if amount > self.balance:
            print(f"Помилка: недостатньо коштів для -{amount}")
            return
        self.balance -= amount

    def info(self):
        print(f"{self.owner}: баланс {self.balance}")


account1 = BankAccount("Ivan", 1000)
account1.deposit(500)
account1.withdraw(300)
account1.withdraw(2000)
account1.deposit(-50)
account1.withdraw(0)

account2 = BankAccount("Olha", 700)
account2.withdraw(200)
account2.deposit(100)
account2.deposit(0)
account2.withdraw(5000)

account1.info()
account2.info()
