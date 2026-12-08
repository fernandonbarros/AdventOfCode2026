import sys

# Check the current limit (usually 1000 by default)
print(sys.getrecursionlimit())

# Increase the limit to a higher number
sys.setrecursionlimit(999999999)


def parse_input(fname):
    with open(fname) as f:
        l = f.readline()
        buttons = [s.strip('[]') for s in l.split(' ')]

    return buttons

buttons = parse_input('day5/input.txt')
print(buttons)


class Microwave:
    def append(self, display, a):
        if display == '0':
            return a
        else:
            return display + a

    def mult(self, display, a):
        return str(int(display)*int(a))

    def div(self, display, a):
        return str(int(display)//int(a))

    def replace(self, display, a, b):
        return display.replace(a, b)

    def oct(self, display):
        return oct(int(display))[2:]

    def bksp(self, display):
        if len(display) == 1:
            return '0'
        else:
            return display[:-1]

    def parse(self, display, btn):
        if btn == 'bksp':
            return self.bksp(display)
        elif btn == 'oct':
            return self.oct(display)
        elif '->' in btn:
            a, b = btn.split('->')
            return self.replace(display, a, b)
        elif '/' in btn:
            a = btn[1:]
            return self.div(display, a)
        elif '*' in btn:
            a = btn[1:]
            return self.mult(display, a)
        else:
            return self.append(display, btn)

    def __str__(self):
        return self.display


def populate_node(graph, steps, node, step, microwave, buttons):
    if step == 3:
        return graph
    
    for btn in buttons:
        new_node = microwave.parse(node, btn)
        if new_node in steps:
            steps[new_node] = min(steps[new_node], step+1)
        else:
            steps[new_node] = step+1
            graph[new_node] = set()
        graph[node].add(new_node)
        graph = populate_node(graph, steps, new_node, step+1, microwave, buttons)
    
    return graph

def populate_node2(graph, node, microwave, buttons):
    for btn in buttons:
        new_node = microwave.parse(node, btn)
        if len(new_node) > 4:
            continue
        if new_node in graph:
            continue
        graph[new_node] = set()
        graph[node].add(new_node)
        graph = populate_node2(graph, new_node, microwave, buttons)
    
    return graph


M = Microwave()
# steps = {'0': 0}
# graph = {'0': set()}
# print(graph)
# populate_node(graph, steps, '0', 0, M, buttons)
# print(graph)
# print(steps)
# print(sum([int(c) for c in graph]))

steps = {'0': 0}
graph2 = {'0': set()}
print(graph2)
populate_node2(graph2,'0', M, buttons)
print(sum([int(c) for c in graph2]))


