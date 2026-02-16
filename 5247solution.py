#5:35 시작 6:11 제출 3/10 Pass 6:36 포기

import sys

sys.stdin = open("input.txt", "r")

from collections import deque

def bfs(curr_val, goal_val):
    q = deque()
    q.append(curr_val)
    visited[curr_val] = 1
    while q:
        val = q.popleft()
        if val == goal_val:
            # return visited[idx]
            return visited[val] - 1
        for next_val in [curr_val + 1, curr_val - 1, curr_val * 2, curr_val - 10]:

            if 0 < next_val <= 1000000 and visited[next_val] == 0:

                # visited[idx + i] = visited[idx] + 1
                visited[next_val] = visited[val] + 1
                q.append(next_val)

T = int(input())

for test_case in range(1, T + 1):
    N, M = map(int, input().split())
    visited = [0] * (M + 1)
    print(f"#{test_case} {bfs(N, M)}")


