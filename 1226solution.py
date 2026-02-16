from collections import deque
import sys

sys.stdin = open('input.txt', 'r')

def bfs(sx, sy):
    q = deque()
    q.append((sx, sy))

    maze[sx][sy] = 1

    while q:
        x, y = q.popleft()

        for i in range(4):
            nx = x + dx[i]
            ny = y + dy[i]

            if 0 <= nx < 16 and 0 <= ny < 16:
                if maze[nx][ny] == 3:
                    return 1

                if maze[nx][ny] == 0:
                    maze[nx][ny] = 1
                    q.append((nx, ny))

    return 0

dx = [0, 1, 0, -1]
dy = [1, 0, -1, 0]

T = 10

for _ in range(T):
    test_case = int(input())

    maze = [list(map(int, input())) for _ in range(16)]

    sx, sy = 0, 0
    for i in range(16):
        for j in range(16):
            if maze[i][j] == 2:
                sx = i
                sy = j
                break
    print(f"#{test_case} {bfs(sx, sy)}")
