with open('input2.txt', 'r') as f:
    data = f.read()

move_dic = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

#part 1
pos = 'r'
res = 0
for ins in data:
    if move_dic[pos] < move_dic[ins]:
        res += abs(move_dic[ins] - move_dic[pos])
    if move_dic[pos] >= move_dic[ins]:
        res += 6 - abs(move_dic[ins] - move_dic[pos])
    pos = ins

print('Part 1 answer: ' + str(res))

#part 2
from collections import Counter
cols = list(move_dic.keys())
able = cols.copy()
cnt = Counter(data)
res2 = 0
cur = 'r'
col = 'r'
dif = 0
def get_next(cur, able):
    mx = 0
    t = 0
    res = ''
    if able == []:
        return '', 0
    if len(able) == 1:
        col = able[0]
        if move_dic[cur] < move_dic[col]:
            t = abs(move_dic[cur] - move_dic[col])
        if move_dic[cur] >= move_dic[col]:
            t = 6 - abs(move_dic[cur] - move_dic[col])
        return able[0], t
    for col in able:
        if move_dic[cur] < move_dic[col]:
            t = abs(move_dic[cur] - move_dic[col])
        if move_dic[cur] >= move_dic[col]:
            t = 6 - abs(move_dic[cur] - move_dic[col])
        if t > mx:
            mx = t
            res = col
    return res, t
for _ in range(6):
    able.remove(col)
    if cnt[col] > 0:
        if dif == 0:
            res2 += cnt[col]*6
        else:
            res2 += (cnt[col] -1)*6 + dif
        cur = col
    col, dif = get_next(cur, able)

print('Part 2 answer: ' + str(res2))