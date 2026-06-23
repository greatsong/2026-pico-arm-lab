# 프로젝트 5-A · 유한상태기계(FSM) 골격  ※ 주석을 코드로 채워 완성하세요
# 예시 상황: 도서관 '입장 카운터'
#   START   → 시작 대기
#   WAITING → 버튼이 눌리길 기다림
#   COUNTING→ 들어온 사람 수를 셈
from machine import Pin
from utime import sleep

button_y = Pin(15, Pin.IN, Pin.PULL_UP)   # Explorer Base의 Y 버튼 = GP15

START, WAITING, COUNTING = 0, 1, 2
state = START

while True:
    if state == START:
        # 사람 수 변수 초기화 (count = 0)
        # state = WAITING 으로 넘어가기
        pass

    elif state == WAITING:
        # 만약 Y 버튼이 눌리면(value()==0)
        #   → state = COUNTING 으로 전이
        pass

    elif state == COUNTING:
        # 사람 수 1 증가시키고 화면/셸에 출력
        # 버튼에서 손을 떼면 다시 state = WAITING
        pass

    sleep(0.05)
