import csv

title_director = {}

with open('nominees.csv', newline='') as f:
  for row in csv.reader(f): 
    title = (row[0])
    director = (row[1])
    title_director[title] = director

input_title = input("Winning title: ")

director = title_director.get(input_title)
print (f"Congratulations: {director}") 
