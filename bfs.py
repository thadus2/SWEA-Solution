from collections import deque

def bfs(sx, sy):
    q = deque()
    q.append((sx, sy))
    visited[sx][sy] = 1

    while q:
        x, y = q.popleft()

        if maze[x][y] == 3:
            return 1

        for i in range(4):
            nx = x + dx[i]
            ny = y + dy[i]
            if 0 <= ny < N and 0 <= nx < N and maze[nx][ny] == 0:
                q.append((nx, ny))
    return 0

dx = [0, 1, 0, -1]
dy = [1, 0, -1, 0]