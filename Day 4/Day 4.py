from builtins import list
from collections import deque

with open('input4.txt', 'r') as f:
    s = [l.strip() for l in f.readlines()]

def match_pat(s, pat):
    for i, ch in enumerate(s):
        if ch != '?' and ch != pat[i % len(pat)]:
            return False
    return True

# part 1

res = 0
cols = ['r', 'o', 'y', 'g', 'b', 'v']
for line in s:
    possible = deque(line[0])
    if line[0]=='?':
        possible = deque(cols.copy())
    while possible:
        t = possible.popleft()
        if match_pat(line, t):
            res += len(t)
            break
        if len(t) < len(line):
            nxt = line[len(t)]
            if nxt == '?':
                for col in cols:
                    possible.append(t + col)
            else:
                possible.append(t + nxt)


print('Part 1 solution = ' + str(res))

# part 2



res = 0
cols = ['r', 'o', 'y', 'g', 'b', 'v']
s = ''.join(s)
for i in range(1, len(s)+1):
    pat = list(s[0:i])
    brk = False
    for x in range(0, len(s), i):
        section = s[x:x+i]
        for t in range(len(section)):
            if section[t] == pat[t] or section[t] == '?':
                pass
            elif pat[t] == '?':
                pat[t] = section[t]
            else:
                brk = True
                break
        if brk:
            break
    else:
        res = len(pat)
        break

print('Part 2 solution = ' + str(res))