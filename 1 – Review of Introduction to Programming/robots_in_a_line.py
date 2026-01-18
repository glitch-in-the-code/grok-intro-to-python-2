line = input("Line: ")


words = line.split()

found = False

for word in words:
    if word == 'ROBOT':
        found = True
        print("There is a big robot in the line.")
        break

    elif word == 'robot':
        found = True
        print("There is a small robot in the line.")
        break

    else:
        lowercase_word = word.lower()  
        if lowercase_word == 'robot':
            found = True
            print("There is a medium sized robot in the line.")  
            break


if found == False:
    print("No robots here.")
    










