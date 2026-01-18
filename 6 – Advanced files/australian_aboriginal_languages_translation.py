dictionary = {}

with open("dictionary.txt", "r") as file:
    for line in file:
        english, translated = line.strip().split(",")
        dictionary[english] = translated

while True:
    sentence = input("English: ").strip()
    if sentence == "":
        break
    words = sentence.split()
    translated_words = [dictionary[word] for word in words]
    print(" ".join(translated_words))
