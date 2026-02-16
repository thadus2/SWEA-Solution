import sys
from collections import deque

sys.stdin = open('input.txt', 'r')

def bfs(S, G):
    q = deque()
    q.append(S)
    visited[S] = 1

    while q:
        node = q.popleft()
        for i in range(V):
            if relation[node][i] == 1 and visited[i] == 0:
                if i == G:
                    return visited[node]
                visited[i] = visited[node] + 1
                q.append(i)

    return 0

T = int(input())

for test_case in range(1, T + 1):
    V, E = map(int, input().split())
    relation = [[0] * V for _ in range(V)]
    visited = [0] * V
    for _ in range(E):
        r1, r2 = map(int, input().split())
        relation[r1 - 1][r2 - 1] = 1
        relation[r2 - 1][r1 - 1] = 1

    S, G = map(int, input().split())

    print(f"#{test_case} {bfs(S - 1, G - 1)}")