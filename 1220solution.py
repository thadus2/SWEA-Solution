import sys

sys.stdin = open('input.txt', 'r')

T = 10

for test_case in range(1, T + 1):

    N = int(input())

    mag = [list(map(int, input().split())) for _ in range(N)]
    cnt = 0
    for mag_col in list(zip(*mag)):
        flag = False
        for n in mag_col:
            if n == 1:
                flag = True
            if n == 2 and flag:
                cnt += 1
                flag = False

    print(f"#{test_case} {cnt}")