import math


def get_station_data(filename: str):
    stations = {}
    with open(filename) as new_file:
        for line in new_file:
            line = line.replace("\n", "")
            parts = line.split(";")
            if parts[0] == "Longitude":
                continue
            longitude = float(parts[0])
            latitude = float(parts[1])
            name = parts[3]
            stations[name] = (longitude, latitude)
    return stations


def distance(stations: dict, station1: str, station2: str):
    longitude1, latitude1 = stations[station1]
    longitude2, latitude2 = stations[station2]

    x_km = (longitude1 - longitude2) * 55.26
    y_km = (latitude1 - latitude2) * 111.2
    distance_km = math.sqrt(x_km**2 + y_km**2)

    return distance_km


def greatest_distance(stations: dict):
    greatest = 0
    farthest_station1 = ""
    farthest_station2 = ""

    for station1 in stations:
        for station2 in stations:
            d = distance(stations, station1, station2)
            if d > greatest:
                greatest = d
                farthest_station1 = station1
                farthest_station2 = station2

    return (farthest_station1, farthest_station2, greatest)


if __name__ == "__main__":
    stations = get_station_data("stations1.csv")
    d = distance(stations, "Designmuseo", "Hietalahdentori")
    print(d)
    d = distance(stations, "Viiskulma", "Kaivopuisto")
    print(d)
    station1, station2, greatest = greatest_distance(stations)
    print(station1, station2, greatest)

# tee ratkaisu tänne
# Write your solution here