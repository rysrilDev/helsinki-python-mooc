if True:
    student_info = input("Student information: ")
    exercise_data = input("Exercises completed: ")
    exam_points = input("Exam points: ")
else:
    # this is the False branch, and is never executed
    student_info = "students1.csv"
    exercise_data = "exercises1.csv"
    exam_points = "exam_points1.csv"

student_names = {}

with open(student_info) as stu_file:
    for line in stu_file:
        parts = line.split(";")
        if parts[0] == "id":
            continue

        student_names[parts[0]] = f"{parts[1]} {parts[2].replace("\n", "")}"

exercises_completed = {}

with open(exercise_data) as exer_data:

    for line in exer_data:
        points = []
        parts = line.strip().split(";")
        if parts[0] == "id":
            continue
        for numbers in parts[1:]:
            points.append(int(numbers))
        exercises_completed[parts[0]] = sum(points)

exam_sums = {}

with open(exam_points) as exam_file:
    for line in exam_file:
        points = [] # in the for loop so for every name the sum of points are different
        parts = line.split(";")
        if parts[0] == "id":
            continue
        for numbers in parts[1:]:
            points.append(int(numbers))
        exam_sums[parts[0]] = sum(points)

total_points = {}
persons_grade = {}
exer_pts = {}
boundaries = [0, 15, 18, 21, 24, 28]

for id, name in student_names.items():
    exer_points = 0
    if id in exercises_completed and id in exam_sums:
        total_completed = exercises_completed[id]
        if total_completed == 40:
            exer_points = 10
        else:
            exer_points = int((total_completed / 40 * 100) // 10)
            total_points[id] = exer_points + exam_sums[id]
        
        exer_pts[id] = exer_points

        total_points[id] = exer_points + exam_sums[id]

        for id, total in total_points.items():
            for g in range(5, -1, -1):          # try grade 5 first, then 4, 3, ...
                if total >= boundaries[g]:
                    persons_grade[id] = g
                    break

print(f"{"name":30}{"exec_nbr":10}{"exec_pts. exm_pts.":20}{"tot_pts.":10}grade")

for id, names in student_names.items():
    print(f"{names:30}{exercises_completed[id]:<10}{exer_pts[id]:<10}{exam_sums[id]:<10}{total_points[id]:<10}{persons_grade[id]:<10}")

# write your solution here

# tee ratkaisu tänne
