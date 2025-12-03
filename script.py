LEFT, RIGHT = 'L', 'R' 
MAX = 100

dial_value = 50
zero_hits = 0

with open('input-test.txt', 'r') as input_f:
    line = [line.strip() for line in input_f]

for command in line:
    direction, dial_dist = command[0], int(command[1:])
    
    if direction == RIGHT:
        dial_value = (dial_value + dial_dist) % MAX
    elif direction == LEFT:
         dial_value = (dial_value - dial_dist) % MAX
    
    if dial_value == 0:
        zero_hits += 1
print(zero_hits)
