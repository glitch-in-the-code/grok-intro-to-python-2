file = open("book.txt").read()
file_lower = file.lower()
file = file_lower.splitlines()

yes = 0

word_anything = input("Word to look for: ")
input = word_anything.lower()

for word in file:
  if input in word:
    print(input + " was found in the book.")
    yes = 1
    break
   

if yes == 0:
    print(input + " was not found in the book.")    
