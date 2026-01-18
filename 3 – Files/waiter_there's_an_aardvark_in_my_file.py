file = open("input.txt").read()
file = file.lower()  
lines_space = file.splitlines()
lines = []

counter = 0
aardvark = False

for line in lines_space:
    counter =int(counter + 1 ) 
    a = line.count('a')
    r = line.count('r')
    d = line.count('d')
    v = line.count('v')
    k = line.count('k') 
    
    if a >= 3 and r >= 2 and d >= 1 and v >= 1 and k >= 1:
        print("Aardvark on line " + str(counter))
       




