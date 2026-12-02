# total number of waypoints - 5 * 6, for all the ones going between same letters
# 5 switches betweeen letters, so 5 * 5 (furthest distance between different letters)
# add both these together for total distance

with open("day-2-data.txt", "r", encoding = "utf-8") as file:
    waypoints = list(file.read())
    total_waypoints = 0
    for item in waypoints:
        total_waypoints += 1

    distance = (total_waypoints - 5) * 6 + 25
    print(distance)