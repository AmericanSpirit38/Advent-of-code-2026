from collections import Counter
import math

with open('input1.txt', 'r') as f:
    data = f.readlines()
    data = [line.strip() for line in data]

#part 1
res = math.prod(list(map(int, [item[0] for item in Counter(data).most_common(3)])))
print('Part 1 answer: ' + str(res))

#part 2
res2 = math.prod(list(map(int, [item[0] for item in Counter(data).most_common()[-1:-4:-1]])))
print('Part 2 answer: ' + str(res2))
