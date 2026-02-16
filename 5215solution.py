import sys

sys.stdin = open('input.txt', 'r')

def dfs(idx, taste, kcal):
    global max_score

    if kcal > L:
        return

    if idx == N:
        if taste > max_score:
            max_score = taste
        return

    curr_taste, curr_kcal = ingredients[idx]

    dfs(idx + 1, taste + curr_taste, kcal + curr_kcal)

    dfs(idx + 1, taste, kcal)

T = int(input())

for test_case in range(1, T + 1):
    max_score = 0
    N, L = map(int, input().split())

    ingredients = [list(map(int, input().split())) for _ in range(N)]

    dfs(0, 0, 0)

    print(f"#{test_case} {max_score}")