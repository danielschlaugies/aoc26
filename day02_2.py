import sys
from collections import Counter

pattern = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"


distances = {}
for i in range(len(pattern)):
    for c in ['r', 'o', 'y', 'g', 'b', 'v']:
        d = 0
        pos = i
        while True:
            if pos < len(pattern) - 1:
                pos += 1
            else:
                pos = 0
            d += 1

            if pattern[pos] == c:
                break

        distances[(i, c)] = (d, pos)

inp = sys.stdin.read()
counts = Counter()

pos = 0
travelled = 0

for c in inp:
    if c != '\n':
        counts[c] += 1

# print(counts)
# print(list(counts))

while counts.total() > 0:

    for c in list(counts):
        if counts[c] == 0:
            del counts[c]

    max_c = ''
    max_d = 0
    for c in list(counts):
        dd, _ = distances[(pos, c)]
        if dd > max_d:
            max_d = dd
            max_c = c

    
    counts[max_c] -= 1
    # print(max_c)
    dd, new_pos = distances[(pos, max_c)]
    travelled += dd
    pos = new_pos

print(travelled)
