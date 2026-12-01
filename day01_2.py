from collections import Counter
import math

with open('day01.txt', 'r') as file:
    d = Counter([int(line) for line in file])
    res = math.prod([i for i, _ in d.most_common()[-3:]])
    print(res)


