from grades import GRADES_FILE, average, get_full_name, get_scores, get_students, letter_grade, read_rows


def test_average_of_simple_numbers():
    assert average([2, 4, 6]) == 4


def test_average_of_first_student():
    assert average([40, 90, 100, 83, 49]) == 72.4


def test_letter_grade():
    assert letter_grade(100) == "A"
    assert letter_grade(93) == "A"
    assert letter_grade(92.9) == "A-"
    assert letter_grade(72.4) == "C-"
    assert letter_grade(60) == "D-"
    assert letter_grade(59.9) == "F"


def test_file_has_16_students():
    rows = read_rows(GRADES_FILE)
    students = get_students(rows)
    assert len(students) == 16


def test_every_row_has_9_values():
    rows = read_rows(GRADES_FILE)
    students = get_students(rows)

    broken_rows = []
    for student in students:
        if len(student) != 9:
            broken_rows.append(get_full_name(student))

    assert broken_rows == []


def test_scores_are_from_0_to_100():
    rows = read_rows(GRADES_FILE)
    students = get_students(rows)

    wrong_scores = []
    for student in students:
        if len(student) != 9:
            continue
        for score in get_scores(student):
            if score < 0 or score > 100:
                wrong_scores.append(get_full_name(student) + ": " + str(score))

    assert wrong_scores == []


def test_grade_in_file_matches_real_grade():
    rows = read_rows(GRADES_FILE)
    students = get_students(rows)

    wrong_grades = []
    for student in students:
        if len(student) != 9:
            continue
        real_grade = letter_grade(average(get_scores(student)))
        grade_in_file = student[8]
        if real_grade != grade_in_file:
            wrong_grades.append(get_full_name(student) + ": в файле " + grade_in_file + ", должна быть " + real_grade)

    assert wrong_grades == []
