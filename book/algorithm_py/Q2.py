import sys
input = sys.stdin.readline

S = input().rstrip()
answer = int(S[0])

for ch in S[1:]:
    if answer + int(ch) > answer * int(ch):
        answer += int(ch)
    else:
        answer *= int(ch)

print(answer)