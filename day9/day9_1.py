def parse_input(file):
    with open(file) as f:
        return [list(l.strip('\n')) for l in f]

traces = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}

def render_grid(grid):
    for l in grid:
        print(''.join(l))

def resolve(grid, i, j):
    n = len(grid)

    certain = set()
    options = set()
    if i > 0:
        if grid[i-1][j] in '|F7':
            certain.add('u')
        elif grid[i-1][j] == '.':
            options.add('u')
    if i < n-1:
        if grid[i+1][j] in '|JL':
            certain.add('d')
        elif grid[i+1][j] == '.':
            options.add('d')
    if j > 0:
        if grid[i][j-1] in '-LF':
            certain.add('l')
        elif grid[i][j-1] == '.':
            options.add('l')
    if j < n-1:
        if grid[i][j+1] in '-7J':
            certain.add('r')
        elif grid[i][j+1] == '.':
            options.add('r')

    if len(certain) == 2:
        path = certain
    elif len(certain) + len(options) == 2:
        path = certain.union(options)
    elif len(certain) == 0 and len(options) == 2:
        path = options
    else:
        return grid

    if path == {'l','r'}:
        grid[i][j] = '-'
    elif path == {'l','u'}:
        grid[i][j] = 'J'
    elif path == {'l','d'}:
        grid[i][j] = '7'
    elif path == {'r','u'}:
        grid[i][j] = 'L'
    elif path == {'r','d'}:
        grid[i][j] = 'F'
    elif path == {'u','d'}:
            grid[i][j] = '|'

    return grid


grid = parse_input('day9/input.txt')
n = len(grid)
unresolved = {(i,j) for i in range(n) for j in range(n) if grid[i][j] == '.'}
previous = 0

while previous != len(unresolved):
    print('\n\n')
    render_grid(grid)
    resolved = set()
    for i, j in unresolved:
        grid = resolve(grid, i, j)
        if grid[i][j] not in  '.#':
            resolved.add((i, j))
    previous = len(unresolved)
    unresolved = unresolved - resolved

total = 0
for i, l in enumerate(grid):
    for j, c in enumerate(l):
        factor = i+1 + 1000*(j)
        total += traces.get(c, 0)*factor
print(total)