from datetime import datetime, timedelta

def final_points():
    dictionary = {}

    with open("start_times.csv", "r") as start_file:
            for line in start_file:
                parts = line.strip().split(";")
                name = parts[0]
    
                with open("submissions.csv", "r") as sub_file:
                    for row in sub_file:
                        list_no = row.strip().split(";")
    
                        if name == list_no[0]:
                            start_time = datetime.strptime(parts[1], "%H:%M")
                            end_time = datetime.strptime(list_no[3], "%H:%M")
                            if end_time - start_time < timedelta(hours=3):
                                if name not in dictionary:
                                    dictionary[name] = {}

                                if list_no[1] not in dictionary[name] or int(list_no[2]) > dictionary[name][list_no[1]]:
                                    dictionary[name][list_no[1]] = int(list_no[2])
                dictionary[name] = sum(dictionary[name].values())
                
    return dictionary

# Write your solution here

if __name__ == "__main__":
    finals = final_points()
    print(final_points())
# Write your solution here