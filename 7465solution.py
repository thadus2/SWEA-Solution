import sys
from collections import deque

sys.stdin = open("input.txt", "r")

def bfs(start_node):
    q = deque()
    q.append((start_node))
    visited[start_node] = 1

    while q:
        node = q.popleft()

        for i in range(N):
            if relations[node][i] == 1 and visited[i] == 0:
                q.append(i)
                visited[i] = 1

T = int(input())

for test_case in range(1, T + 1):
    N, M = map(int, input().split())
    relations = [[0] * N for _ in range(N)]
    visited = [0] * N
    for i in range(M):
        r1, r2 = map(int, input().split())
        relations[r1 - 1][r2 - 1] = 1
        relations[r2 - 1][r1 - 1] = 1
    count = 0
    for i in range(N):
        if visited[i] == 0:
            count += 1
            bfs(i)
    print(f"#{test_case} {count}")