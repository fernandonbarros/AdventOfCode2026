def parse_input(fname):
    with open(fname) as f:
        lights = {}
        for line in f:
            source, sinks = line.strip("\n").split('-')
            sinks = [int(s) for s in sinks.split(',')]
            lights[int(source)] = sinks
    return lights

lights = parse_input('day6/input.txt')

graph = {}
for u in lights:
    for v in lights[u]:
        if u not in graph:
            graph[u] = set()
        graph[u].add(v)

        if v not in graph:
            graph[v] = set()
        graph[v].add(u)

side = int(len(graph)**0.5)-1

def shortest_path(graph, src):
    dist = {l: -1 for l in graph}

    dist[src] = 0
    queue = [src]
    # parent = {src: None}

    while queue:
        cur = queue.pop(0)
        for nxt in graph[cur]:
            if dist[nxt] == -1:
                dist[nxt] = dist[cur] + 1
                # parent[nxt] = cur
                queue.append(nxt)
    return dist#, parent

def flip_y(pts):
    return {k: (pts[k][0], -pts[k][1]) for k in pts}

def translate(pts, target, target_key):
    di = target[0] - pts[target_key][0]
    dj = target[1] - pts[target_key][1]
    return {k: (pts[k][0]+di, pts[k][1]+dj) for k in pts}

def rotate(pts):
    return {k: (pts[k][1], -pts[k][0]) for k in pts}

corners = [c for c in graph if len(graph[c]) == 2]
# a c
# b d
dist = shortest_path(graph, corners[0])

c = {
    'a': corners[0],
    'b': corners[1],
    'c': corners[3],
    'd': corners[2]
}

## locate points
pts = {
    'a': (0,0),
    'b': (40,0),
    'c': (0, 40),
    'd': (40,40)
}

print(pts)
print(rotate(pts))
to_locate = (1, 2, 3, 2026)
for n in to_locate:
    dist = shortest_path(graph, n)
    dj = (dist[c['a']] + dist[c['b']] - side)//2
    di = dist[c['a']] - dj
    pts[n] = (di, dj)

## flip y
pts_flip = flip_y(pts)
print(pts)

valid = {
    1: (47,30),
    2: (29,59),
    3: (56,35)
}

for i in range(5):
    if pts[1]==valid[1] and pts[2]==valid[2] and pts[3]==valid[3]:
        print("Match pts")
        print(pts)
        break
    if pts_flip[1]==valid[1] and pts_flip[2]==valid[2] and pts_flip[3]==valid[3]:
        print("Match pts flip")
        print(pts_flip)
        break
    pts = rotate(pts)
    pts = translate(pts, valid[2], 2)

    pts_flip = rotate(pts_flip)
    pts_flip = translate(pts_flip, valid[2], 2)