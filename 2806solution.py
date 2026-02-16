# import sys
#
# sys.stdin = open('input.txt', 'r')

def dfs(sx, sy, count):
     return

dx = [0, 1, 0, -1]
dy = [1, 0, -1, 0]
# T = int(input())

# for test_case in range(1, T + 1):
# N = int(input())
N = 7
chess = [[0] * N for _ in range(N)]
x, y = 2, 1
for i in range(N):
    chess[x][i] = 1
    chess[i][y] = 1
    # if i + x - y >= 0:
    #     chess[i + x - y][i] = 1
    if N - i - 1 + y - x>= 0:
        chess[N - i - 1 + y - x][i] = 1
for i in chess:
    print(i)