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

print(graph)

side = int(len(graph)**0.5)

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


# Find all four corners
corners = [c for c in graph if len(graph[c]) == 2]
# Find the longest shortest path between corners (diagonal)
dist = shortest_path(graph, corners[0])

# Find diagonal
diag = corners[0]

for c in corners[1:]:
    if dist[c] > dist[diag]:
        diag = c

# Find points with half distance
half_dist = dist[diag]//2
s1 = {d for d in dist if dist[d] == half_dist}

# Find the longest shortest path between corners (diagonal)
corners.remove(diag)
dist = shortest_path(graph, corners[-1])
s2 = {d for d in dist if dist[d] == half_dist}

print(s1.intersection(s2))