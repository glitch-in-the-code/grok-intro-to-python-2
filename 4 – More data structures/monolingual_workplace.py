people_languages = {}

while True:
    line = input("Line: ").strip()
    if line == "":
        break
    parts = line.split()
    language = parts[0]
    speakers = parts[1:]
    for person in speakers:
        if person not in people_languages:
            people_languages[person] = set()
        people_languages[person].add(language)

monolinguals = [p for p, langs in people_languages.items() if len(langs) == 1]

if monolinguals:
    for person in monolinguals:
        print(f"{person} is monolingual.")
else:
    print("Everyone is multilingual!")
