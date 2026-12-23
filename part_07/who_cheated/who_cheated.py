from datetime import datetime, timedelta

def cheaters():
    cheater = []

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
                        if end_time - start_time > timedelta(hours=3):
                            if name not in cheater:
                                cheater.append(name)

    return cheater

# Write your solution here

if __name__ == "__main__":
    cheater_list = cheaters()
