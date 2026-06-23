# 프로젝트 9-A · 액추에이터 — 서보모터 각도 제어
# 서보는 PWM '펄스폭'으로 각도를 정한다(약 1.0ms~2.0ms).
# ※ 책 코드는 duty_u16에 ns값을 넣는 실수가 있어, 여기서는 duty_ns로 통일(정확).
from machine import Pin, PWM
from utime import sleep

MID = 1500000     # 가운데(약 1.5ms)
MIN = 1000000     # 한쪽 끝(약 1.0ms)
MAX = 2000000     # 반대 끝(약 2.0ms)
SERVOPIN = 15
SERVOFREQ = 50    # 서보 표준 주파수 50Hz

servo = PWM(Pin(SERVOPIN))
servo.freq(SERVOFREQ)
servo.duty_ns(MID)       # 가운데로 초기화
sleep(1)

while True:
    servo.duty_ns(MIN); sleep(1)   # 최소 위치
    servo.duty_ns(MID); sleep(1)   # 가운데
    servo.duty_ns(MAX); sleep(1)   # 최대 위치
