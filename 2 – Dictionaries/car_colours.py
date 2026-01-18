counts = {}

while True:
    colour = input("Car: ").strip()
    if colour == "":
        break
    if colour in counts:
        counts[colour] += 1
    else:
        counts[colour] = 1

for colour in counts:
    print(f"Cars that are {colour}: {counts[colour]}")
