def parse_input(fname):
    with open(fname) as f:
        lines = f.readlines()

    trees = []
    for i, l in enumerate(lines):
        for j, c in enumerate(l.strip("\n")):
            if c == '#':
                trees.append((i, j))
    size = len(lines)
    return trees, size


trees, size = parse_input('day3/input.txt')
trees = set(trees)

total = 0
for t in trees:
    k = 1
    while t[0]+k < size and t[1]+k < size:
        edges = {(t[0]+k, t[1]), (t[0]+k, t[1]+k), (t[0], t[1]+k)}
        if len(trees.intersection(edges)) == 3:
            total += 1
        k += 1

print(total)