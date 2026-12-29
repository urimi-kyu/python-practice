N = int(input())

result = list(map(int,input().split()))

result.sort()
answer = 0
count = 0

for i in result:
    count += 1
    if count >= i:
        answer += 1
        count = 0
print(answer)
