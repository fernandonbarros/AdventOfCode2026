def parse_input(fname):
    with open(fname) as f:
        instructions = {}
        for line in f:
            l = line.strip('\n')

            if 'is at' in l:
                key, coord = l.split(' is at ')
                x, y = coord.split(',')
                instructions[key] = (int(x), int(y))
            elif 'between' in l:
                key, refs = l.split(' is between ')
                refs = refs.split(' and ')
                instructions[key] = (refs[0], refs[1])
            else:
                key, other = l.split(' is ')
                delta, ref = other.split(' from ')
                dx, dy = delta.split(',')
                instructions[key] = (ref, (int(dx), int(dy)))
    return instructions

instructions = parse_input('day7/input.txt')

def find_item(instructions, cur):
    if isinstance(instructions[cur][0], int):
        return instructions[cur]
    elif isinstance(instructions[cur][1], str):
        l = find_item(instructions, instructions[cur][0])
        r = find_item(instructions, instructions[cur][1])
        x = l[0] + (r[0]-l[0])/2
        y = l[1] + (r[1]-l[1])/2
        return (x, y)
    else:
        ref = find_item(instructions, instructions[cur][0])
        delta = instructions[cur][1]

        return (ref[0]+delta[0], ref[1]+delta[1])



def find_item_advanced(instructions, item):
    items = {}
    # unresolved = {key for key in instructions}
    resolved = set()
    # Parse all is
    for cur in instructions:
        if isinstance(instructions[cur][0], int):
            items[cur] = instructions[cur]

    remaining = set(instructions.keys())-set(items.keys())

    while item not in items:
        print(len(items))
        # Parse others until True
        for cur in remaining:
            if instructions[cur][0] in items:
                if isinstance(instructions[cur][1], tuple):
                    ref = instructions[cur][0]
                    delta = instructions[cur][1]
                    items[cur] = (items[ref][0]+delta[0], items[ref][1]+delta[1])
                else:
                    a=1
            elif instructions[cur][1] in items:
                a=1
            # between
            # if isinstance(instructions[cur][1], str):
            #     l = instructions[cur][0]
            #     r = instructions[cur][1]
            #     if cur in items and l in items and r not in items:
            #         x = items[cur][0] + items[cur][0] - items[l][0]
            #         y = items[cur][1] + items[cur][1] - items[l][1]
            #         items[r] = (x, y)
            #         # unresolved.remove(r)
            #     elif cur in items and r in items and l not in items:
            #         x = items[cur][0] + items[cur][0] - items[r][0]
            #         y = items[cur][1] + items[cur][1] - items[r][1]
            #         items[l] = (x, y)
            #         # unresolved.remove(l)
            #     elif instructions[cur][0] in items and instructions[cur][1] in items and cur not in items:
            #         l = find_item(instructions, instructions[cur][0])
            #         r = find_item(instructions, instructions[cur][1])
            #         x = l[0] + (r[0]-l[0])/2
            #         y = l[1] + (r[1]-l[1])/2
            #         items[cur] = (x, y)
            #         # unresolved.remove(cur)
            # else:
            #     # is from
            #     ref_item = instructions[cur][0]
            #     delta = instructions[cur][1]
            #     if cur in items:
            #         cur_pos = items[cur]
            #         items[ref_item] = (cur_pos[0]-delta[0], cur_pos[1]-delta[1])
            #         # unresolved.remove(ref_item)
            #     elif ref_item in items:
            #         ref = items[ref_item]
            #         items[cur] = (ref[0]+delta[0], ref[1]+delta[1])
            #         # unresolved.remove(cur)
            #     else:
            #         continue
            #     if ref_item not in items:
            #         continue
    return items[item]

print(find_item_advanced(instructions, 'X'))