dict_array = []
scrabble_dict = {}
counter = 0

file = open("scrabble_letters.txt").read()
file = file.lower()
file = file.splitlines()


for line in file:
    line = line.split()
    for word in line:
        dict_array.append(word) 
        counter += 1 
        if counter == 2: 
             counter = 0
             for word in dict_array:
                 value = (dict_array[0])
                 key = (dict_array[1])
                 scrabble_dict[key] = value
             dict_array = []

user_input = input("Word: ").lower()

#split_word = user_input.split()
letters = list(user_input)

score = 0
for letter in letters:
    value = scrabble_dict[letter]
    value = int(value)
    score += value 

print(f"{score} points")