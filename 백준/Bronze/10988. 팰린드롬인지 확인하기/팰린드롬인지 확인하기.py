import sys

input = sys.stdin.readline

class Pal:
    def __init__(self, word):
        self.word = word

    def isPal(self):
        n = len(self.word)
        for i in range(n//2):
            if self.word[i] != self.word[n-1-i]:
                return 0
        return 1


name = input().strip()

a = Pal(name)
print(a.isPal())

# 더 간결한 코드: 뒤집은 문자열과 비교
# word = input().strip()
# print(1 if word == word[::-1] else 0)
