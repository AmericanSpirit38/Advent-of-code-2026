from collections import deque
from itertools import product

# raw input
with open('input5.txt', 'r') as f:
    line = f.read().strip()
    com = line.split()

# function setup
def ap(data, val):
    if data == 0:
        return val
    return int(str(data) + str(val))
def mul(data, val):
    return val * data
def div(data, val):
    return data // val
def rep(data, vala, valb):
    return int(str(data).replace(vala, valb))
def octa(data):
    return oct(data)[2:]
def bck(data):
    if len(str(data)) == 1:
        return 0
    return int(str(data)[:-1])
# input processing
t = []
for cm in com:
    if 'bksp' in cm:
        t.append(tuple([5]))
    elif 'oct' in cm:
        t.append(tuple([4]))
    elif '->' in cm:
        a1, a2 = cm.split('->')
        a1 = int(a1[1:])
        a2 = int(a2[:-1])
        t.append((3, a1, a2))
    elif '/' in cm:
        _, a = cm.split('/')
        a = int(a[:-1])
        t.append((2, a))
    elif '*' in cm:
        _, a = cm.split('*')
        a = int(a[:-1])
        t.append((1, a))
    else:
        a = cm[1:-1]
        t.append((0, a))


# part 1
resset = set()
for r in range(1, 4):
    for p in product(t, repeat=r):
        string = 0
        for command in p:
            commandid = command[0]
            if commandid == 0:
                string = ap(int(string), int(command[1]))
            elif commandid == 1:
                string = mul(int(string), command[1])
            elif commandid == 2:
                string = div(int(string), command[1])
            elif commandid == 3:
                string = rep(int(string), str(command[1]), str(command[2]))
            elif commandid == 4:
                string = int(octa(int(string)))
            elif commandid == 5:
                string = bck(int(string))
        resset.add(string)

print('Part one solution:', sum(resset))

# part 2
resset2 = set()
q = deque([0])
while q:
    item = q.pop()
    vals = []
    for command in t:
        commandid = command[0]
        if commandid == 0:
            vals.append(ap(int(item), int(command[1])))
        elif commandid == 1:
            vals.append(mul(int(item), command[1]))
        elif commandid == 2:
            vals.append(div(int(item), command[1]))
        elif commandid == 3:
            vals.append(rep(int(item), str(command[1]), str(command[2])))
        elif commandid == 4:
            vals.append(int(octa(int(item))))
        elif commandid == 5:
            vals.append(bck(int(item)))
    for val in vals:
        if val not in resset2:
            if len(str(val)) <= 4:
                resset2.add(val)
                q.append(val)
        else:
            pass

print('Part two solution:', sum(resset2))