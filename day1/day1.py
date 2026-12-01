def parse_input(fname):
    with open(fname) as f:
        lines = f.readlines()

    ids = []
    for l in lines:
        l = l.strip("\n")
        n = int(l)
        ids.append(n)
    return ids

ids = parse_input('day1/input.txt')


counts = {}
for n in ids:
    if n not in counts:
        counts[n] = 1
    else:
        counts[n] += 1

counts = sorted(counts, key=lambda x: counts[x], reverse=True)

result = 1
for n in counts[:3]:
    result *= n
print(f"Product of top 3: {result}")

result = 1
for n in counts[-3:]:
    result *= n
print(f"Product of bottom 3: {result}")