def parse_input(file):
    with open(file) as f:
        return [list(l.strip('\n')) for l in f]

def render_grid(grid):
    for l in grid:
        print(''.join(l))

def get_options(grid, i, j):
    n = len(grid)

    options = {c for c in '|-F7LJ'}
    if i == 0 or grid[i-1][j] in '-JL#':
        options -= {c for c in '|JL'}

    if i == n-1 or grid[i+1][j] in '-7F#':
        options -= {c for c in '|7F'}
    
    if j == 0 or grid[i][j-1] in '|J7#':
        options -= {c for c in '-J7'}

    if j == n-1 or grid[i][j+1] in '|LF#':
        options -= {c for c in '-LF'}

    return list(options)

def pick_option(options, grid, i, j):
    if len(options) == 0:
        return None
    elif len(options) == 1:
        return next(iter(options))
    else:
        for o in options:
            if o == '-' and grid[i][j-1] != '.' and grid[i][j+1] != '.':
                return '-'
            elif o == '|' and grid[i-1][j] != '.' and grid[i+1][j] != '.':
                return '|'
            elif o == 'F' and grid[i+1][j] != '.' and grid[i][j+1] != '.':
                return 'F'
            elif o == '7' and grid[i][j-1] != '.' and grid[i+1][j] != '.':
                return '7'
            elif o == 'L' and grid[i-1][j] != '.' and grid[i][j+1] != '.':
                return 'L'
            elif o == 'J' and grid[i-1][j] != '.' and grid[i][j-1] != '.':
                return 'J'
    return None

def compute_time(grid):
    traces = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13
    }

    total = 0
    for i, l in enumerate(grid):
        for j, c in enumerate(l):
            factor = i+1 + 1000*(j)
            total += traces.get(c, 0)*factor
    return total

grid = parse_input('day9/test.txt')
n = len(grid)
unresolved = {(i,j) for i in range(n) for j in range(n) if grid[i][j] == '.'}
previous = 0


# Part 1
while previous != len(unresolved):
    print('\n\n')
    render_grid(grid)
    resolved = set()
    for i, j in unresolved:
        options = get_options(grid, i, j)
        value = pick_option(options, grid, i, j)
        if value:
            grid[i][j] = value
            resolved.add((i,j))
    previous = len(unresolved)
    unresolved = unresolved - resolved

print(compute_time(grid))

# Part 2
# Solve grid
# Compute remaining options
# Loop
## Try one of the options
## Try to compute grid to completion

# Alternative
# Solve grid
# Starting from the first corner
# Navigate through the maze
# When unknown, try options, compute grid
# Keep navigating until return to start
# If there are still damaged traces, recursion