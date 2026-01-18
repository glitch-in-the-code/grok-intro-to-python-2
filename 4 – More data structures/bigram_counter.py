user_input = True
bigram_dict = {}
blank = " "
bigrams = []

while user_input:
    line = input("Line: ")
    if line == "":
        user_input = False  
    else:
        line = line.lower()
        words = line.split()
        
        for word in range(len(words) - 1):  
            word_1 = words[word]
            word_2 = words[word + 1]
            bigram = word_1 + blank + word_2
            bigrams.append(bigram)

for bigram in bigrams:
    if bigram in bigram_dict:
        bigram_dict[bigram] += 1
    else:
        bigram_dict[bigram] = 1

for bigram in bigram_dict:
    key_value = int(bigram_dict.get(bigram))
    if key_value > 1:
        print(bigram + ": " + str(key_value)) 