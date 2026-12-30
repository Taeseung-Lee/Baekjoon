import sys

input = sys.stdin.readline

num = [1, 1, 2, 2, 2, 8]
n = list(map(int, input().split()))

for i in range(6):
    print(num[i] - n[i], end = " ")