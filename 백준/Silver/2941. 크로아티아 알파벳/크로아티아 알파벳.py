import sys

input = sys.stdin.readline

words = input().strip()

count = 0

for i in range(len(words)):
    if words[i] in "=-":
        continue
    elif words[i:i+3] == 'dz=':
        continue
    elif words[i:i+2] in ('lj', 'nj'):
        continue
    else:
        count += 1

print(count)