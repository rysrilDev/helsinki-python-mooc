
student_data = input("Student information: ")
exercise_data = input("Exercises completed: ")
exam_data = input("Exam points: ")
course_info = input("Course information: ")

def grade(points):
    a = 0
    limits = [15, 18, 21, 24, 28]
    while a < 5 and points >= limits[a]:
        a += 1
    return a

def to_points(number):
    return number // 4

students = {}
with open(student_data) as file:
    for row in file:
        parts = row.split(";")
        if parts[0] == "id":
            continue
        students[parts[0]] = f"{parts[1]} {parts[2].strip()}"

exercises = {}
with open(exercise_data) as file:
    for row in file:
        parts = row.split(";")
        if parts[0] == "id":
            continue

        esum = 0
        for i in range(1, 8):
            esum += int(parts[i])

        exercises[parts[0]] = esum

exams = {}
with open(exam_data) as file:
    for row in file:
        parts = row.split(";")
        if parts[0] == "id":
            continue

        esum = 0
        for i in range(1, 4):
            esum += int(parts[i])

        exams[parts[0]] = esum

course_name = ""
credits = ""
with open(course_info) as file:
    for row in file:
        row = row.strip()

        if row.startswith("name:"):
            course_name = row.split(":", 1)[1].strip()

        elif row.startswith("study credits:"):
            credits = row.split(":", 1)[1].strip()

with open("results.txt", "w") as txt_file, \
     open("results.csv", "w") as csv_file:

    course_header = f"{course_name}, {credits} credits"

    txt_file.write(course_header + "\n")
    txt_file.write("=" * len(course_header) + "\n")

    # Write table header
    txt_file.write(f"{'name':30}{'exec_nbr':<10}{'exec_pts.':<10}{'exm_pts.':<10}{'tot_pts.':<10}{'grade':<10}\n")

    for eid, name in students.items():
        exec_nbr = exercises[eid]
        exec_score = to_points(exec_nbr)
        exam_points = exams[eid]
        total_points = exec_score + exam_points
        final_grade = grade(total_points)

        txt_file.write(f"{name:30}{exec_nbr:<10}{exec_score:<10}{exam_points:<10}{total_points:<10}{final_grade:<10}\n")
        csv_file.write(f"{eid};{name};{final_grade}\n")


print("Results written to files results.txt and results.csv")
