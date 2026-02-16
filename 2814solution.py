import sys

sys.stdin = open('input.txt', 'r')

def dfs(node, depth):
    global max_depth
    visited[node] = 1
    if depth > max_depth:
        max_depth = depth
    for i in range(N):
        if tree[node][i] == 1 and visited[i] == 0:
            dfs(i, depth + 1)

    visited[node] = 0

T = int(input())

for test_case in range(1, T + 1):
    max_depth = 0
    N, M = map(int, input().split())
    tree = [[0] * N for _ in range(N)]
    visited = [0] * N
    for _ in range(M):
        r1, r2 = map(int, input().split())
        tree[r1 - 1][r2 - 1] = 1
        tree[r2 - 1][r1 - 1] = 1

    for i in range(0, N):
        dfs(i, 1)
    # print(visited)
    print(f"#{test_case} {max_depth}")