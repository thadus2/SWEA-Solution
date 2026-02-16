import sys

sys.stdin = open('input.txt', 'r')

def dfs(sx, sy):
    global can_arrive
    visited[sx][sy] = 1
    if maze[sx][sy] == 3:
        can_arrive = 1
        return

    if can_arrive:
        return
    for i in range(4):
        nx = sx + dx[i]
        ny = sy + dy[i]
        if 0 <= nx < N and 0 <= ny < N:
            if maze[nx][ny] != 1 and visited[nx][ny] == 0:
                dfs(nx, ny)
    return

dx = [0, 1, 0, -1]
dy = [1, 0, -1, 0]
T = int(input())

for test_case in range(1, T + 1):
    can_arrive = 0
    N = int(input())

    maze = [list(map(int, input())) for _ in range(N)]
    visited = [[0] * N for _ in range(N)]

    for i in range(N):
        for k in range(N):
            if maze[i][k] == 2:
                dfs(i, k)

    print(f"#{test_case} {can_arrive}")