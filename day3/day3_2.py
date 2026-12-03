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

def parse_input2(fname):
    with open(fname) as f:
        lines = f.readlines()

    grid = [c.strip('\n') for c in lines]
    return grid



# def valid_edges(edges, size):
#     for edge in edges:
#         if not (0 <= edge[0] < size) or not (0 <= edge[1] < size):
#             return False
#     return True

grid = parse_input2('day3/input.txt')
total = 0
for i, l in enumerate(grid):
    for j, c in enumerate(l):
        print(i, j)
        if c == '#':
            # Check edge sizes
            for k in range(len(grid)):
                # Check rotations
                for r in range(k):
                    corners = ((i+r, j+k-r), (i+k, j+k-2*r), (i+k-r, j-r))
                    square = True
                    for c in corners:
                        if not (0 <= c[0] < len(grid)) or not (0 <= c[1] < len(grid)) or grid[c[0]][c[1]] == '.':
                            square = False
                            break
                    total += square

print(total)