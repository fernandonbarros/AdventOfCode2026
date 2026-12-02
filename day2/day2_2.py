def parse_input(fname):
    with open(fname) as f:
        l = f.readline()

    l = l.strip("\n")
    return l

l = parse_input('day2/input.txt')
waypoints = {c: i for i, c in enumerate('roygbv')}
instructions = {}
for c in l:
    if c not in instructions:
        instructions[c] = 1
    else:
        instructions[c] += 1

pos = 0
total_distance = 0
while instructions:
    print(instructions)
    print(total_distance)
    c = 'roygbv'[pos]
    if c in instructions:
        total_distance += 6*instructions[c]
        del instructions[c]
    else:
        new_pos = pos
        while 'roygbv'[new_pos] not in instructions:
            new_pos = (new_pos - 1) % 6
        if new_pos < pos:
            total_distance += (6 - pos) + new_pos
        else:
            total_distance += new_pos - pos
        pos = new_pos
        instructions['roygbv'[pos]] -= 1
        if instructions['roygbv'[pos]] == 0:
            del instructions['roygbv'[pos]]
print(total_distance)
    





# # pos = pos % 7
# pos = 0
# total_distance = 0
# for c in l:
#     if pos >= waypoints[c]:
#         distance = (6 - pos) + waypoints[c]
#     else:
#         distance = waypoints[c] - pos
#     total_distance += distance
#     pos = waypoints[c]
#     print(f"Moved {distance} to {c}")
# print(total_distance)
