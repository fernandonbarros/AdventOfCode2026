import re

def parse_input(fname):
    with open(fname) as f:
        lines = [l.strip('\n') for l in f]
    barcode = ''.join(lines)
    return barcode

def my_match(instruction, barcode):
    for i, c in enumerate(barcode):
        ii = i % len(instruction)
        if c == '.' or instruction[ii] == '.':
            continue
        if c != instruction[ii]:
            return False
    return True

barcode = parse_input("day4/input.txt")
barcode = barcode.replace('?', '.')

unknowns = [i for i in range(len(barcode)) if barcode[i] == '.']

for i in range(1, len(barcode)):
    # print(f"\n{barcode[:i]}")
    n = len(barcode) // i
    r = len(barcode) % i

    possible_instructions = [barcode[:i]]
    success = False
    while possible_instructions:
        instruction = possible_instructions.pop(0)
        print('\t', instruction)
        matches = True
        for i, c in enumerate(barcode):
            ii = i % len(instruction)
            if instruction[ii] == '.':
                instruction = instruction[:ii] + c + instruction[ii+1:]
            elif c == '.' or c == instruction[ii]:
                continue
            else:
                matches = False
                break
        success = False
        if matches:
            if '.' in instruction:
                new_instructions = [instruction.replace('.', c, 1) for c in 'roygbv']
                possible_instructions = new_instructions
            else:
                success = True
                break

    if success:
        break
    
print(len(instruction))