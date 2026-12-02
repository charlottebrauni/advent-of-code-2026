with open("day-2-data.txt", "r", encoding = "utf-8") as file:
    waypoints_all = file.read()

    waypoints = list(waypoints_all)
    position_order = {"r" : 0, "o" : 1, "y" : 2, "g" : 3, "b" : 4, "v" : 5}

    print(waypoints)

    distance = 0
    previous = 0
    for waypoint in waypoints:
        current = position_order[waypoint]
        if current - previous < 0:
            distance += current + 6 - previous
        elif current == previous:
            distance += 6
        else:
            distance += current - previous
        previous = current

    print(distance)