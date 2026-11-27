import csv

GRADES_FILE = "data/grades.csv"


def read_rows(file_name):
    rows = []
    with open(file_name, encoding="utf-8") as file:
        reader = csv.reader(file, skipinitialspace=True)
        for row in reader:
            if len(row) > 0:
                rows.append(row)
    return rows


def get_students(rows):
    return rows[1:]


def get_full_name(student):
    first_name = student[1]
    last_name = student[0]
    return first_name + " " + last_name


def get_scores(student):
    scores = []
    for position in range(3, 8):
        score = float(student[position])
        scores.append(score)
    return scores


def average(numbers):
    total = 0
    for number in numbers:
        total = total + number
    return total / len(numbers)


def letter_grade(average_score):
    if average_score >= 93:
        return "A"
    elif average_score >= 90:
        return "A-"
    elif average_score >= 87:
        return "B+"
    elif average_score >= 83:
        return "B"
    elif average_score >= 80:
        return "B-"
    elif average_score >= 77:
        return "C+"
    elif average_score >= 73:
        return "C"
    elif average_score >= 70:
        return "C-"
    elif average_score >= 67:
        return "D+"
    elif average_score >= 63:
        return "D"
    elif average_score >= 60:
        return "D-"
    else:
        return "F"


def main():
    rows = read_rows(GRADES_FILE)
    students = get_students(rows)

    for student in students:
        name = get_full_name(student)

        if len(student) != 9:
            print(name, "- ошибка в данных: в строке", len(student), "значений вместо 9")
            continue

        scores = get_scores(student)
        student_average = average(scores)
        calculated_grade = letter_grade(student_average)
        grade_in_file = student[8]

        if calculated_grade == grade_in_file:
            result = "совпадает"
        else:
            result = "НЕ совпадает"

        print(name, "- среднее", round(student_average, 2), "- по расчёту", calculated_grade,
              "- в файле", grade_in_file, "-", result)


if __name__ == "__main__":
    main()
