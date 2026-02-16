import sys

sys.stdin = open('input.txt', 'r')

def dfs(x, y, z):
    global turn

    if not x % 2:
        x //= 2
        turn = (turn + 1) % 2
        dfs(x, y, z)
        dfs(x, y, z)
    elif not y % 2:
        y //= 2
        turn = (turn + 1) % 2
        dfs(x, y, z)
        dfs(x, y, z)
    elif not z % 2:
        z //= 2
        turn = (turn + 1) % 2
        dfs(x, y, z)
        dfs(x, y, z)
    else:
        return

T = int(input())

for test_case in range(1, T + 1):
    turn = 1
    x, y, z = map(int, input().split())
    dfs(x, y, z)
    print((turn + 1))