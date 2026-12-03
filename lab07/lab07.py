#завдання 1
with open("text.txt", "r", encoding="utf-8") as file:
    text = file.read()

with open("text.txt", "r", encoding="utf-8") as file:
    lines_count = 0
    words_count = 0
    longest_number = 0
    longest_length = 0
    longest_text = ""
    for number, line in enumerate(file, start=1):
        line = line.strip()  
        lines_count += 1
        words_count += len(line.split())
        if len(line) > longest_length:
            longest_length = len(line)
            longest_number = number
            longest_text = line

print("Рядків:", lines_count)
print("Слів:", words_count)
print("Символів:", len(text))
print(f"Найдовший рядок: №{longest_number}, {longest_length} символів")
print("Текст:", longest_text)

#завдання 2
fragment = input("Фрагмент: ").strip().lower()
found = False
with open("text.txt", "r", encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        line = line.strip()
        if fragment in line.lower():
            print(f"{number}: {line}")
            found = True
if not found:
    print("Збігів немає.")

#завдання 3
students = []
with open("students.txt", "r", encoding="utf-8") as file:
    for line in file:
        line = line.strip()
        if line == "":
            continue
        name, score = line.split(";")
        score = int(score)
        if score > 80:
            students.append([name, score])

students.sort(key=lambda student: student[1], reverse=True)

with open("result.txt", "w", encoding="utf-8") as file:
    for name, score in students:
        print(f"{name};{score}", file=file)
print("Файл result.txt створено.")


#завдання 4
def read_grades(file_name):
    data = {}
    with open(file_name, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if line == "":
                continue
            name, subject, grade = line.split(";")
            if name not in data:
                data[name] = []
            data[name].append(int(grade))
    return data

def average(grades):
    return sum(grades) / len(grades)

def make_results(data):
    results = []
    for name in data:
        results.append([name, len(data[name]), average(data[name])])
    results.sort(key=lambda item: item[2], reverse=True)
    return results

def write_report(results, file_name):
    best = results[0][2]
    best_names = []
    for item in results:
        if item[2] == best:
            best_names.append(item[0])
    with open(file_name, "w", encoding="utf-8") as file:
        for name, count, avg in results:
            print(f"{name} — оцінок: {count} — середній: {avg:.2f}", file=file)
        print("Найкращий результат:", file=file)
        print(f"{' та '.join(best_names)} — {best:.2f}", file=file)

grades = read_grades("grades.csv")
results = make_results(grades)
write_report(results, "report.txt")
print("Файл report.txt створено.")


