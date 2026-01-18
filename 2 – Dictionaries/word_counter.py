occurrences = {}

while True:
    line = input("Enter line: ").strip()
    if line == "":
        break
    words = line.split()
    for word in words:
        if word in occurrences:
            occurrences[word] += 1
        else:
            occurrences[word] = 1

for word in sorted(occurrences):
    print(word, occurrences[word])
