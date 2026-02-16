import sys
from collections import deque

sys.stdin = open("input.txt", "r")

def bfs(sx, sy):
    q = deque()
    q.append((sx, sy))
    visited[sx][sy] = 1
    while q:
        x, y = q.popleft()
        for i in range(4):
            nx = x + dx[i]
            ny = y + dy[i]

            if 0 <= nx < N and 0 <= ny < N:
                if maze[nx][ny] == 3:
                    return visited[x][y] - 1
                if visited[nx][ny] == 0 and maze[nx][ny] == 0:
                    visited[nx][ny] = visited[x][y] + 1
                    q.append((nx, ny))

    return 0


dx = [0, 1, 0, -1]
dy = [1, 0, -1, 0]
T = int(input())

for test_case in range(1, T + 1):
    N = int(input())
    maze = [list(map(int, input())) for _ in range(N)]
    visited = [[0 for _ in range(N)] for _ in range(N)]
    sx, sy = 0, 0

    for i in range(N):
        for j in range(N):
            if maze[i][j] == 2:
                sx, sy = i, j
    print(f"#{test_case} {bfs(sx, sy)}")