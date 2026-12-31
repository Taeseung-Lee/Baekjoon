import sys

input = sys.stdin.readline

num = int(input())

total = 0

for i in range(num):
    ocount, scount = 0, 0

    words = input().strip()

    for j in range(len(words)-1):
        if words[j] != words[j+1]:
            ocount += 1
        else:
             continue

    sort = sorted(words)

    for k in range(len(words)-1):
            if sort[k] != sort[k+1]:
                scount += 1
            else:
                 continue

    if ocount != scount:
         total += 1

print(num - total)