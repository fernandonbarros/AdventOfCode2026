def parse_input(fname):
    with open(fname) as f:
        l = f.readline()

    l = l.strip("\n")
    return l

l = parse_input('day2/input.txt')
waypoints = {c: i for i, c in enumerate('roygbv')}
print(f"Waypoints: {waypoints}")
# pos = pos % 7
pos = 0
total_distance = 0
for c in l:
    if pos >= waypoints[c]:
        distance = (6 - pos) + waypoints[c]
    else:
        distance = waypoints[c] - pos
    total_distance += distance
    pos = waypoints[c]
    print(f"Moved {distance} to {c}")
print(total_distance)
