with open("day-4-data.txt", "r", encoding = "utf-8") as file:
    file = file.read()
    file = file.replace("\n", "")
    count = 0
    for p in range(1, len(file) + 1):
        groups = {}
        ok = True
        for i, letter in enumerate(file):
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