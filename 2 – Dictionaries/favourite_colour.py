name_colour = {}

for name in range(1,100):
    name = input('Name and colour: ')
    if len(name) < 2: 
        break

    parts = name.split()

   
    

    name = parts[0]    
    colour = parts[1]
    name_colour[name] = colour

for name in name_colour:
    print (name + " " + name_colour[name])
   
   