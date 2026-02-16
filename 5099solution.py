import sys

sys.stdin = open('input.txt', 'r')

from collections import deque

T = int(input())

for test_case in range(1, T + 1):
    N, M = map(int, input().split())

    pizzas = list(map(int, input().split()))

    idx = 0
    q = deque()
    pizzas = list(zip(pizzas, [i + 1 for i in range(M)]))
    for i in range(M):
        pizzas[i] = list(pizzas[i])
    for _ in range(N):
        q.append(pizzas[idx])
        idx += 1
    while len(q) > 1:
        curr_pizza = q.popleft()
        curr_pizza[0] //= 2
        if curr_pizza[0] != 0:
            q.append(curr_pizza)
        if len(q) <= N - 1 and idx < M:
            q.append(pizzas[idx])
            idx += 1
    print(f"#{test_case} {q[0][1]}")

    