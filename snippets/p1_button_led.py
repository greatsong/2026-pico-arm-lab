# 프로젝트 1 · 입력 → 상태 → 출력
# 버튼을 누르면 LED가 20초 동안 켜졌다가 스스로 꺼진다.
# 보드: Raspberry Pi Pico 2 WH + Pimoroni Pico Explorer Base
from machine import Pin
from utime import sleep

# Explorer Base의 A 버튼 = GP12
# PULL_UP(풀업): 안 누르면 1, 누르면 0 으로 읽힌다.
button_a = Pin(12, Pin.IN, Pin.PULL_UP)

# 피코 2 W 내장 LED (보드에 "LED"라는 이름의 핀)
led = Pin("LED", Pin.OUT)

ON, OFF = 1, 0
TIME_FOR_LIGHT = 20      # LED를 켜둘 시간(초)
countdown = 0            # 남은 시간을 세는 '상태 변수'

while True:
    if button_a.value() == 0:        # 버튼이 눌리면 (풀업이라 0 = 눌림)
        countdown = TIME_FOR_LIGHT   # 카운터를 20으로 '재충전'
        led.value(ON)                # LED 켜기

    if countdown > 0:                # 아직 시간이 남아 있으면
        countdown -= 1               # 1초씩 줄이고
        sleep(1)                     # 1초 기다린다
    else:                            # 다 끝나면
        led.value(OFF)               # LED 끄기
        sleep(0.1)
