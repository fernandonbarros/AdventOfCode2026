import re

def parse_input(fname):
    with open(fname) as f:
        lines = [l.strip('\n') for l in f]

    return lines

barcodes = parse_input("day4/input.txt")
total = 0


for b in barcodes:
    print(f"---{b}---")
    pattern = b.replace('?', '.')
    instructions = ['']
    success = False
    for c in b:
        # Generate possible instructions
        if c == '?':
            instructions = [i+color for i in instructions for color in 'roygbv']
        else:
            instructions = [i+c for i in instructions]
        print(instructions)
        # Test instructions
        for instruction in instructions:
            n = len(pattern) // len(instruction)
            r = len(pattern) % len(instruction)
            generated_barcode = n*instruction + instruction[:r]
            if re.fullmatch(pattern, generated_barcode):
                total += len(instruction)
                success = True
                break
        if success:
            break

print(total)