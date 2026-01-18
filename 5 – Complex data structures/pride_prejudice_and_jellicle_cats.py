file = open("novel.txt").read()
words = file.split()
uppercase_words = {}
counter = 0

for word in words:
    if word[0].isupper():  
        if word in uppercase_words:
            uppercase_words[word] += 1  
        else:
            uppercase_words[word] = 1 

sorted_words = sorted(uppercase_words, key=lambda item: uppercase_words[item], reverse=True)


while counter < 3:  
    for word in sorted_words:
        number = uppercase_words[word]
        print(number, word)
        counter += 1 
        if counter >= 3: 
            break
