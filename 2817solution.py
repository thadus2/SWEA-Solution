import sys

sys.stdin = open('input.txt', 'r')

def dfs(idx, sum):
    global counts
    if sum == K:
        counts += 1
        return
    if idx == N or sum > K:
        return
    dfs(idx + 1, sum + arr[idx])
    dfs(idx + 1, sum)
    return

T = int(input())

for test_case in range(1, T + 1):
    counts = 0
    N, K = map(int, input().split())

    arr = list(map(int, input().split()))
    dfs(0, 0)

    print(f"#{test_case} {counts}")