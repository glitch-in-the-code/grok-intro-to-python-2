grid_size = int(input("Grid size: "))
grid = [['.' for _ in range(grid_size)] for _ in range(grid_size)]
x, y = 0, 0
grid[y][x] = 'x'

def print_grid():
    for row in grid:
        print(''.join(row))

while True:
    direction = input("Direction: ")
    if direction == '':
        break
    if direction == 'left':
        x -= 1
    elif direction == 'right':
        x += 1
    elif direction == 'up':
        y -= 1
    elif direction == 'down':
        y += 1
    grid[y][x] = 'x'
    print_grid()
