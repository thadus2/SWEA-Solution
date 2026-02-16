import sys

sys.stdin = open("input.txt", 'r')

def check_omok():
    for i in range(N):
        for k in range(N):
            if omok_pan[i][k] == 'o':
                x, y = i, k
                for n in range(4):
                    count = 1
                    for j in range(5):
                        nx, ny = x + dx[n] * j, y + dy[n] * j
                        if nx < N and 0 <= ny < N:
                            if omok_pan[nx][ny] == 'o':
                                x, y = nx, ny
                                count += 1
                            else:
                                break
                    if count >= 5:
                        return 'YES'

    return 'NO'

dx = [0, 1, 1, 1]
dy = [1, 1, 0, -1]
T = int(input())

for test_case in range(1, T + 1):
    N = int(input())
    omok_pan = [input() for _ in range(N)]

    print(f"#{test_case} {check_omok()}")

