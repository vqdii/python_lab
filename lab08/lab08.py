#завдання 1
try:
    a = float(input("A: "))
    b = float(input("B: "))
except ValueError:
    print("Помилка: потрібно ввести числа.")
else:
    operation = input("Операція: ").strip()
    if operation == "+":
        print("Результат:", a + b)
    elif operation == "-":
        print("Результат:", a - b)
    elif operation == "*":
        print("Результат:", a * b)
    elif operation == "/":
        try:
            print("Результат:", a / b)
        except ZeroDivisionError:
            print("Помилка: на нуль ділити не можна.")
    else:
        print("Помилка: невідома операція.")


#завдання 2
def input_grade():
    while True:
        try:
            grade = int(input("Оцінка: "))
        except ValueError:
            print("Помилка: потрібно ввести ціле число.")
            continue
        try:
            if grade < 1 or grade > 12:
                raise ValueError("оцінка повинна бути від 1 до 12.")
        except ValueError as error:
            print("Помилка:", error)
        else:
            return grade

grade = input_grade()
print("Прийнято:", grade)


#завдання 3
students = ["Anna", "Ivan", "Olha", "Taras"]
subjects = {"Python": 11, "Math": 10, "History": 9}

print("1 - учень, 2 - предмет")
choice = input("Ваш вибір: ").strip()

if choice == "1":
    try:
        index = int(input("Індекс: "))
        if index < 0:
            raise IndexError
        print("Учень:", students[index])
    except ValueError:
        print("Помилка: індекс повинен бути цілим числом.")
    except IndexError:
        print("Помилка: учня з таким індексом немає.")
elif choice == "2":
    subject = input("Предмет: ").strip()
    try:
        print("Оцінка:", subjects[subject])
    except KeyError:
        print("Помилка: такого предмета немає.")
else:
    print("Помилка: невідомий пункт меню.")


#завдання 4
def read_students(file_name):
    good = []
    skipped = 0
    with open(file_name, "r", encoding="utf-8") as file:
        for number, line in enumerate(file, start=1):
            line = line.strip()
            parts = line.split(";")
            if len(parts) != 2 or parts[0].strip() == "":
                print(f"Рядок {number} пропущено: неправильний формат запису.")
                skipped += 1
                continue
            name = parts[0].strip()
            try:
                score = int(parts[1])
            except ValueError:
                print(f"Рядок {number} пропущено: бал не є числом.")
                skipped += 1
                continue
            if score < 0 or score > 100:
                print(f"Рядок {number} пропущено: бал поза діапазоном.")
                skipped += 1
                continue
            good.append([name, score])
    return good, skipped

def write_report(students, file_name):
    students.sort(key=lambda student: student[1], reverse=True)
    with open(file_name, "w", encoding="utf-8") as file:
        for name, score in students:
            print(f"{name};{score}", file=file)

try:
    good, skipped = read_students("students.txt")
except FileNotFoundError:
    print("Помилка: файл students.txt не знайдено.")
else:
    write_report(good, "report.txt")
    print("Правильних записів:", len(good))
    print("Пропущено:", skipped)
    print("Створено report.txt")
