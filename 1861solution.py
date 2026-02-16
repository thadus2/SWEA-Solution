import sys

sys.stdin = open('input.txt', 'r')

# 델타 탐색 (상하좌우)
dx = [0, 1, 0, -1]
dy = [1, 0, -1, 0]

T = int(input())

for test_case in range(1, T + 1):
    N = int(input())
    square = [list(map(int, input().split())) for _ in range(N)]

    max_cnt = 0  # 최대 이동 거리
    start_num = 0  # 그 때의 시작 방 번호

    # 1. 모든 방을 순회하면서 '출발점'이 될 자격이 있는지 본다.
    for i in range(N):
        for j in range(N):

            # [필살기] 가지치기: 내 주변에 '내 값 - 1'인 방이 있나?
            # 만약 있다면, 나는 출발점이 아님! (그 전 방에서 오면 되니까) -> Pass
            is_start = True
            for k in range(4):
                nx = i + dx[k]
                ny = j + dy[k]
                if 0 <= nx < N and 0 <= ny < N:
                    if square[nx][ny] == square[i][j] - 1:
                        is_start = False
                        break

            # 출발할 자격이 없는 놈이면 건너뛰기 (시간 절약 대박!)
            if not is_start:
                continue

            # 2. 여기서부터는 반복문(while)으로 쭉 따라가기 (BFS/DFS 대체)
            # 재귀 없이 그냥 좌표만 갱신하면서 이동하면 됨
            cur_x, cur_y = i, j
            cnt = 1

            while True:
                found_next = False
                for k in range(4):
                    nx = cur_x + dx[k]
                    ny = cur_y + dy[k]

                    if 0 <= nx < N and 0 <= ny < N:
                        # 내 값 + 1인 방을 찾으면 이동!
                        if square[nx][ny] == square[cur_x][cur_y] + 1:
                            cur_x, cur_y = nx, ny
                            cnt += 1
                            found_next = True
                            break  # 방향 찾았으니 for문 탈출하고 다음 while로

                # 4방향 다 봤는데 갈 곳 없으면 종료
                if not found_next:
                    break

            # 3. 기록 갱신 (문제 조건: 개수가 같으면 작은 방 번호)
            if cnt > max_cnt:
                max_cnt = cnt
                start_num = square[i][j]
            elif cnt == max_cnt:
                if square[i][j] < start_num:
                    start_num = square[i][j]

    print(f"#{test_case} {start_num} {max_cnt}")