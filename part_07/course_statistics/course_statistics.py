import urllib.request, json, math

def data_read():
    my_request = urllib.request.urlopen("https://studies.cs.helsinki.fi/stats-mock/api/courses")
    data = my_request.read()
    exercises = json.loads(data)
    return exercises

def retrieve_all():
    my_list = [

    ]

    exers = data_read()

    for exer in exers:
        if exer["enabled"] == True:
            full_name = exer["fullName"]
            name = exer["name"]
            year = exer["year"]
            exercises = sum(exer["exercises"])
            my_tuple = (full_name, name, year, exercises)
            my_list.append(my_tuple)
    return my_list

def retrieve_course(course_name: str):
    my_dic = {}

    my_req = urllib.request.urlopen(f"https://studies.cs.helsinki.fi/stats-mock/api/courses/{course_name}/stats")
    data = my_req.read()
    exercises = json.loads(data)

    my_dic["weeks"] = len(exercises)
    students = []
    total_hours = []
    exer_total = []
    for exer in exercises.values():
        students.append(exer["students"])
        total_hours.append(exer["hour_total"])
        exer_total.append(exer["exercise_total"])
    my_dic["students"] = max(students)
    my_dic["hours"] = sum(total_hours)
    my_dic["hours_average"] = math.floor(sum(total_hours) / max(students))
    my_dic["exercises"] = sum(exer_total)
    my_dic["exercises_average"] = math.floor(sum(exer_total) / max(students))

    return my_dic
    
# Write your solution here

if __name__ == "__main__":
    print(retrieve_all())
    print(retrieve_course("docker2019"))