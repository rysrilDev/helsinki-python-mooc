if False:
    student_info = input("Student information: ")
    exercise_data = input("Exercises completed: ")
else:
    # now this is the False branch, and is never executed
    student_info = "students1.csv"
    exercise_data = "exercises1.csv"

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

for id, name in student_names.items():
    if id in exercises_completed:
        total_completed = exercises_completed[id]
        print(f"{name} {total_completed}")
    else:
        print(f"{name} 0 completed")
    


# write your solution here