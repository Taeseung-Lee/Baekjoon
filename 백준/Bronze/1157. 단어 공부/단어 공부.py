import sys

input = sys.stdin.readline

word = input().strip()

change = [
    chr(ord(ch)-32) if 'a' <= ch <= 'z' else ch
    for ch in word
]

count = [0]*26

for ch in change:
    count[ord(ch)-ord('A')] += 1

m = max(count)

if count.count(m) > 1:
    print("?")
else:
    print(chr(count.index(m) + ord('A')))