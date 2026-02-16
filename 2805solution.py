import sys

sys.stdin = open('input.txt', 'r')

T = int(input())

for test_case in range(1, T + 1):
    N = int(input())

    farm = [list(map(int, input())) for _ in range(N)]

    mid = N // 2

    price = 0
    for i in range(mid + 1):
        price += farm[i][mid]
        price += farm[-i - 1][mid]
        for k in range(1, i + 1):
            price += farm[i][mid - k]
            price += farm[i][mid + k]
            price += farm[-i - 1][mid - k]
            price += farm[-i - 1][mid + k]
    price -= sum(farm[mid])
    print(f"#{test_case} {price}")
