with open("day-3-data.txt", "r", encoding = "utf-8") as file:
    # create set with (row, col) coordinates for all hashes
    trees = set()
    for row, line in enumerate(file, start = 1):
        length = row
        for col, item in enumerate(line, start = 1):
            if item == "#":
                trees.add((row, col))

    width = len(line)
    count = 0
    for tree in trees:
    # check set for hashes arranged in squares as trees
        row, col = tree
        for size in range(1, width):
            right_top = row, (col + size)
            left_bottom = (row + size), col
            right_bottom = (row + size), (col + size)
            if right_top in trees and left_bottom in trees and right_bottom in trees:
                count += 1   
    # check set for hashes arranged in rotated squares as trees
        for x in range(1, width):
            for y in range(1, length):
                right_top = (row + x), (col + y)
                left_bottom = (row + y), (col - x)
                right_bottom = (row + x + y), (col + y - x)
                if right_top in trees and left_bottom in trees and right_bottom in trees:
                    count += 1           
    print(count)