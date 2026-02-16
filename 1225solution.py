import sys
from collections import deque

sys.stdin = open('input.txt', 'r')

T = 10

for _ in range(T):
    test_case = int(input())

    pw = list(map(int, input().split()))

    q = deque(pw)
    curr_pw = q.popleft()
    while curr_pw > 0:
        for i in range(1, 6):
            curr_pw -= i
            if curr_pw <= 0:
                q.append(0)
                break
            q.append(curr_pw)
            curr_pw = q.popleft()

    print(f"#{test_case}", *q)