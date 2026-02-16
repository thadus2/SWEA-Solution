import sys

sys.stdin = open('input.txt', 'r')

T = int(input())

for test_case in range(1, T + 1):
    N = int(input())
    lord = list(map(int, input().split()))

    sums = []
    for i in range(1,N - 1):
        curr_sum = 0
        temp = lord[i]
        lord[i] = -200
        for k in range(1, N):
            if lord[k] == -200:
                continue
            if lord[k - 1] == -200:
                curr_sum += abs(lord[k] - lord[k - 2])
            else:
                curr_sum += abs(lord[k] - lord[k - 1])
        lord[i] = temp
        sums.append(curr_sum)
    print(f"#{test_case} {min(sums)}")