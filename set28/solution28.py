# 28세트: 2문제
# 문제 설명은 problems.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성하면 됩니다.


def snail_position(n, target):
    """1. 가운데가 1이고 위→오른쪽→아래→왼쪽으로 시계 방향으로 커지는 n x n 달팽이 배열에서 target의 [행, 열](1부터) 구하기
    (예: n=5, target=10 -> [1, 2])"""
    result = [[0] * n for _ in range(n)]
    mid = n//2
    result[mid][mid] = 1
    dr = [-1,0,1,0]
    dc = [0,1,0,-1]
    num = 1
    row,col = mid,mid
    d= 0
    if target ==1:
        return [row +1,col+1]
    for i in range(1,n):   
        if i == n-1:
            for _ in range(3):
                for _ in range(i):
                    row = row+dr[d]
                    col = col+dc[d]
                    num = num+1
                    result[row][col] = num
                    if result[row][col] == target:
                        return[row +1,col +1]
                d = (d+1) % 4
        else:
            for _ in range(2):
                for _ in range(i):
                    row = row+dr[d]
                    col = col+dc[d]
                    num = num+1
                    result[row][col] = num
                    if result[row][col] == target:
                        return[row +1,col +1]
                d = (d+1) % 4




def robot_walk(grid, r, c, d):
    dc = [0,1,0,-1]
    dr = [-1,0,1,0]
    dir = d
    answer = 0
    result = {}
    row = r
    col = c

    while True:
        if (row,col) not in result:          # 처음 온 칸
            result[(row,col)] = [dir]
            answer += 1
        elif dir in result[(row,col)]:       # 위치와 방향이 모두 같음
            return answer
        else:                                # 칸은 같지만 방향이 다름
            result[(row,col)].append(dir)

        next_row = row + dr[dir]
        next_col = col + dc[dir]
        if (0 <= next_row < len(grid)) and (0 <= next_col < len(grid[0])) and grid[next_row][next_col] != '1':
            row = next_row
            col = next_col
        else:
            dir = (dir + 1) % 4
        