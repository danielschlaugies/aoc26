import sys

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

print(distances)
inp = sys.stdin.read()

pos = 0
travelled = 0
for c in inp:
    if c != '\n':
        d, new_pos = distances[(pos, c)]
        travelled += d
        pos = new_pos

print(travelled)



