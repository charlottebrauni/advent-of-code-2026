with open("day-4-data.txt", "r", encoding = "utf-8") as file:
    count = 0
    for line in file:
        line = line.strip()
        for p in range(1, len(line) + 1):
            groups = {}
            ok = True
            for i, letter in enumerate(line):
                if letter == "?":
                    continue
                group = i % p
                if group in groups:
                    if groups[group] != letter:
                        ok = False
                        break
                else:
                    groups[group] = letter
            if ok is True:
                count += p
                break
    print(count)