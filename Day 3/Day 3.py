with open('input3.txt', 'r') as f:
    lines = f.readlines()

    data = []
    for line in lines:
        data.append(list(line.strip()))


n1, n2 = len(data), len(data[0])


# part 1
res = 0

def get_squares(data, x, y, n1, n2):
    t = int(min(n1-y, n2-x))
    rs = 0
    for i in range(1, t):
        if data[y+i][x+i] == '#' and data[y+i][x] == '#' and data[y][x+i] == '#':
            rs += 1
    return rs
for y in range(n1):
    for x in range(n2):
        cur = data[y][x]
        if cur == '#':
            res += get_squares(data, x, y, n1, n2)

print('Part 1 result = ' + str(res))

#part 2

res = 0
def get_squares2(data, x, y, n1, n2):
    rs = 0
    for a in range(1, int(min(n2 - x, n1 - y))):
        for b in range(0, min(x, n1 - 1 - y - a) + 1):
            if (data[y + b][x + a] == '#' and
                data[y + a + b][x + a - b] == '#' and
                data[y + a][x - b] == '#'):
                rs += 1
    return rs
for y in range(n1):
    for x in range(n2):
        cur = data[y][x]
        if cur == '#':
            res += get_squares2(data, x, y, n1, n2)

print('Part 2 result = ' + str(res))
