# 프로젝트 5-B · 유한상태기계(FSM) 완성본 — 도서관 입장 카운터
from machine import Pin
from utime import sleep

button_y = Pin(15, Pin.IN, Pin.PULL_UP)   # Y 버튼 = GP15
led = Pin("LED", Pin.OUT)

START, WAITING, COUNTING = 0, 1, 2
state = START
count = 0

while True:
    if state == START:
        count = 0
        print("카운터 시작! Y 버튼을 누르면 1명 입장")
        state = WAITING

    elif state == WAITING:
        led.off()
        if button_y.value() == 0:          # 버튼이 눌리면
            state = COUNTING               # 세는 상태로 전이

    elif state == COUNTING:
        count += 1                         # 한 명 입장
        print("입장 인원:", count, "명")
        led.on()
        while button_y.value() == 0:       # 손을 뗄 때까지 대기(중복 방지)
            sleep(0.01)
        state = WAITING                    # 다시 대기 상태로

    sleep(0.02)
