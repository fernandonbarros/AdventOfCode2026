def parse_input(fname):
    with open(fname) as f:
        l = f.readline().strip('\n')
        seed = l.split(': ', maxsplit=1)[1]

        l = f.readline().strip('\n')
        start = int(l.split(': ', maxsplit=1)[1])

        l = f.readline().strip('\n')
        length = int(l.split(': ', maxsplit=1)[1])
    return seed, start, length

seed, start, length = parse_input('day8/test2.txt')
s = seed
i = 0
# Extend string
while len(s) < start+length:
    subs = s[i:2*i+1]
    s += subs[::-1]
    i += 1
    print(s)

# Get password
print(f"Password: {s[start-1:start-1+length]}")