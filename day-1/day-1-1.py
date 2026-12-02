def get_key(counts):
    return counts[1]

def most_common(values, k = 3):
    counts = {}
    for value in values:
        if value in counts:
            counts[value] += 1
        else:
            counts[value] = 1

    ranked = sorted(counts.items(), key = get_key, reverse = False)
    return ranked[:k]

with open("day-1-data.txt", "r", encoding = "utf-8") as file:
    values = []
    for line in file:
        values.append(line.strip())

final = []
for item in most_common(values):
    final.append(item[0])
print(final)

total = 0
for item in final:
    if total == 0:
        total = int(item)
    else:
        total *= int(item)
print(total)