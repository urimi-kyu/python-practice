# 11세트 모범 답안 (다 풀고 나서 확인하세요)


def power_mod(a, n, m):
    if n == 0:
        return 1 % m
    half = power_mod(a, n // 2, m)
    result = half * half % m
    if n % 2 == 1:
        result = result * a % m
    return result


def generate_parentheses(n):
    result = []

    def go(current, opened, closed):
        if len(current) == 2 * n:
            result.append(current)
            return
        if opened < n:
            go(current + "(", opened + 1, closed)
        if closed < opened:
            go(current + ")", opened, closed + 1)

    go("", 0, 0)
    return result


def distinct_permutations(s):
    letters = sorted(s)
    used = [False] * len(letters)
    result = []

    def go(current):
        if len(current) == len(letters):
            result.append("".join(current))
            return
        for i in range(len(letters)):
            if used[i]:
                continue
            # 같은 글자는 앞의 것부터 써야 해서, 앞의 같은 글자가 안 쓰였으면 건너뛴다
            if i > 0 and letters[i] == letters[i - 1] and not used[i - 1]:
                continue
            used[i] = True
            current.append(letters[i])
            go(current)
            current.pop()
            used[i] = False

    go([])
    return result


def count_subsets(nums, target):
    def go(i, remain):
        if remain < 0:
            return 0
        if i == len(nums):
            return 1 if remain == 0 else 0
        return go(i + 1, remain - nums[i]) + go(i + 1, remain)

    return go(0, target)


def count_paths(grid):
    rows, cols = len(grid), len(grid[0])
    if grid[0][0] == 1 or grid[rows - 1][cols - 1] == 1:
        return 0
    visited = [[False] * cols for _ in range(rows)]

    def go(r, c):
        if r == rows - 1 and c == cols - 1:
            return 1
        visited[r][c] = True
        total = 0
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 0 and not visited[nr][nc]:
                total += go(nr, nc)
        visited[r][c] = False
        return total

    return go(0, 0)
