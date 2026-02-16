import sys


# sys.stdin = open('input.txt', 'r')

def dfs(change):
    global max_value

    # 1. 현재 상태를 숫자로 만들기
    val = int("".join(money))

    # [최적화 핵심] 가지치기 (Pruning)
    # "이 숫자(val)를, 이 횟수(change)에 만든 적 있나?"
    # 있다면 굳이 또 계산할 필요 없음! (중복 제거)
    if (val, change) in visited:
        return

    # 방문 기록 남기기 (도장 쾅!)
    visited.add((val, change))

    # 2. 종료 조건: N번 교환 완료
    if change == N:
        if val > max_value:
            max_value = val
        return

    # 3. 교환 로직 (백트래킹)
    # i는 처음부터, k는 i 뒤부터 (중복 교환 방지)
    for i in range(size):
        for k in range(i + 1, size):
            # (1) 교환 (Swap)
            money[i], money[k] = money[k], money[i]

            # (2) 깊이 들어가기 (재귀)
            dfs(change + 1)

            # (3) 원상 복구 (Backtrack) - 이게 제일 중요해!!
            money[i], money[k] = money[k], money[i]


T = int(input())

for test_case in range(1, T + 1):
    arr = input().split()
    money = list(arr[0])  # 전역 변수로 사용 (백트래킹 하니까 복사 필요 X)
    N = int(arr[1])
    size = len(money)

    max_value = 0
    visited = set()  # 중복 방문 체크용 (값, 횟수)

    dfs(0)

    print(f"#{test_case} {max_value}")