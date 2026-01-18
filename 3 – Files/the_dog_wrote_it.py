file = open('letter.txt').read()
word = "WOOF!"
counter = 0

text = file.splitlines()

f = open("fixed.txt", "w")

for line in text:
  if word not in line:
    f.write(line + "\n")

f.close()



fixed = open('fixed.txt').read()
fixed_text = fixed.splitlines()

for line in fixed_text:
  print (line)